"""Rotina de backup criptografado e ensaio de restauração do PostgreSQL (RNF06)."""

import argparse
import base64
import json
import os
import shutil
import subprocess
import tempfile
import time
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from io import BytesIO
from pathlib import Path
from uuid import uuid4

from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from PIL import Image
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL, make_url

from app.core.clock import store_today
from app.core.config import Settings
from app.main import create_app

RTO_LIMIT_SECONDS = 8 * 3600
TRACKED_TABLES = (
    "parts",
    "part_codes",
    "vehicle_applications",
    "stock_movements",
    "sales",
    "sale_items",
)


class BackupRestoreError(RuntimeError):
    """Falha na geração ou restauração de cópia de segurança."""


@dataclass(frozen=True)
class RestoreDrillReport:
    elapsed_seconds: float
    rto_limit_seconds: int
    encrypted_size_bytes: int
    table_counts_source: dict[str, int]
    table_counts_restored: dict[str, int]
    balances_source: dict[str, int]
    balances_restored: dict[str, int]
    photo_restored_matches: bool


def _resolve_gpg() -> str:
    found = shutil.which("gpg")
    if found:
        return found
    git_bin = shutil.which("git")
    if git_bin:
        candidate = Path(git_bin).resolve().parents[1] / "usr" / "bin" / "gpg.exe"
        if candidate.exists():
            return str(candidate)
    raise BackupRestoreError("Executável gpg não encontrado para criptografia AES-256.")


def _validate_passphrase(passphrase: str) -> bytes:
    if not passphrase or not passphrase.strip():
        raise BackupRestoreError("Informe uma senha não vazia para criptografar o backup.")
    return passphrase.encode("utf-8")


def _pg_env_and_target(url: URL, *, inside_container: bool) -> tuple[dict[str, str], list[str]]:
    if not url.database:
        raise BackupRestoreError("A URL de conexão precisa informar o nome do banco.")
    env = os.environ.copy()
    if url.password:
        env["PGPASSWORD"] = url.password
    sslmode = url.query.get("sslmode")
    if isinstance(sslmode, str) and sslmode:
        env["PGSSLMODE"] = sslmode
    host = "127.0.0.1" if inside_container else (url.host or "127.0.0.1")
    port = "5432" if inside_container else str(url.port or 5432)
    args = ["-h", host, "-p", port]
    if url.username:
        args.extend(["-U", url.username])
    args.extend(["-d", url.database])
    return env, args


def _run_pg_dump(url: URL, *, docker_container: str | None) -> bytes:
    dump_flags = ["--format=custom", "--no-owner", "--no-acl"]
    if docker_container:
        _, target_args = _pg_env_and_target(url, inside_container=True)
        cmd = ["docker", "exec"]
        if url.password:
            cmd.extend(["-e", f"PGPASSWORD={url.password}"])
        cmd.extend([docker_container, "pg_dump", *dump_flags, *target_args])
        result = subprocess.run(cmd, capture_output=True, check=False)
    else:
        pg_dump_bin = shutil.which("pg_dump")
        if not pg_dump_bin:
            raise BackupRestoreError("Executável pg_dump não encontrado no ambiente.")
        env, target_args = _pg_env_and_target(url, inside_container=False)
        result = subprocess.run(
            [pg_dump_bin, *dump_flags, *target_args],
            env=env,
            capture_output=True,
            check=False,
        )
    if result.returncode != 0 or not result.stdout:
        raise BackupRestoreError("Falha ao exportar cópia lógica do PostgreSQL com pg_dump.")
    return result.stdout


def _run_pg_restore(url: URL, dump_bytes: bytes, *, docker_container: str | None) -> None:
    restore_flags = [
        "--format=custom",
        "--clean",
        "--if-exists",
        "--no-owner",
        "--no-acl",
        "--exit-on-error",
    ]
    if docker_container:
        _, target_args = _pg_env_and_target(url, inside_container=True)
        cmd = ["docker", "exec", "-i"]
        if url.password:
            cmd.extend(["-e", f"PGPASSWORD={url.password}"])
        cmd.extend([docker_container, "pg_restore", *restore_flags, *target_args])
        result = subprocess.run(cmd, input=dump_bytes, capture_output=True, check=False)
    else:
        pg_restore_bin = shutil.which("pg_restore")
        if not pg_restore_bin:
            raise BackupRestoreError("Executável pg_restore não encontrado no ambiente.")
        env, target_args = _pg_env_and_target(url, inside_container=False)
        result = subprocess.run(
            [pg_restore_bin, *restore_flags, *target_args],
            input=dump_bytes,
            env=env,
            capture_output=True,
            check=False,
        )
    if result.returncode != 0:
        raise BackupRestoreError("Falha ao restaurar cópia no PostgreSQL com pg_restore.")


def create_encrypted_backup(
    database_url: str,
    output_path: Path,
    passphrase: str,
    *,
    docker_container: str | None = None,
) -> Path:
    secret = _validate_passphrase(passphrase)
    if not database_url or not database_url.strip():
        raise BackupRestoreError("Informe a URL do banco para gerar o backup.")
    url = make_url(database_url)
    gpg_bin = _resolve_gpg()
    dump_bytes = _run_pg_dump(url, docker_container=docker_container)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp_dir:
        raw_path = Path(tmp_dir) / "database.dump"
        raw_path.write_bytes(dump_bytes)
        encrypt = subprocess.run(
            [
                gpg_bin,
                "--batch",
                "--yes",
                "--pinentry-mode",
                "loopback",
                "--passphrase-fd",
                "0",
                "--symmetric",
                "--cipher-algo",
                "AES256",
                "--output",
                str(output_path),
                str(raw_path),
            ],
            input=secret,
            capture_output=True,
            check=False,
        )
    if encrypt.returncode != 0 or not output_path.exists():
        raise BackupRestoreError("Falha ao criptografar o arquivo de backup com AES-256.")
    return output_path


def restore_encrypted_backup(
    database_url: str,
    input_path: Path,
    passphrase: str,
    *,
    docker_container: str | None = None,
) -> None:
    secret = _validate_passphrase(passphrase)
    if not input_path.exists():
        raise BackupRestoreError("Arquivo de backup criptografado não encontrado.")
    url = make_url(database_url)
    gpg_bin = _resolve_gpg()

    with tempfile.TemporaryDirectory() as tmp_dir:
        decrypted_path = Path(tmp_dir) / "restored.dump"
        decrypt = subprocess.run(
            [
                gpg_bin,
                "--batch",
                "--yes",
                "--pinentry-mode",
                "loopback",
                "--passphrase-fd",
                "0",
                "--decrypt",
                "--output",
                str(decrypted_path),
                str(input_path),
            ],
            input=secret,
            capture_output=True,
            check=False,
        )
        if decrypt.returncode != 0 or not decrypted_path.exists():
            raise BackupRestoreError("Não foi possível descriptografar o arquivo de backup.")
        dump_bytes = decrypted_path.read_bytes()

    _run_pg_restore(url, dump_bytes, docker_container=docker_container)


def _sample_png_data_url() -> str:
    buffer = BytesIO()
    image = Image.new("RGB", (8, 8), color=(198, 40, 40))
    image.save(buffer, format="PNG")
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def _table_counts(database_url: str) -> dict[str, int]:
    engine = create_engine(database_url)
    try:
        with engine.connect() as conn:
            return {
                table: int(conn.scalar(text(f"SELECT count(*) FROM {table}")) or 0)
                for table in TRACKED_TABLES
            }
    finally:
        engine.dispose()


def _populate_sample_store(database_url: str) -> tuple[dict[str, str], bytes]:
    alembic_cfg = Config("alembic.ini")
    previous = os.environ.get("DATABASE_URL")
    os.environ["DATABASE_URL"] = database_url
    try:
        command.upgrade(alembic_cfg, "head")
    finally:
        if previous is None:
            os.environ.pop("DATABASE_URL", None)
        else:
            os.environ["DATABASE_URL"] = previous

    today = store_today().isoformat()
    with TestClient(create_app(Settings(_env_file=None, database_url=database_url))) as client:
        p1 = client.post(
            "/parts",
            json={
                "manufacturer_code": "FLT-RNF06",
                "name": "Filtro de óleo RNF06",
                "category": "Filtros",
                "equivalent_codes": ["EQ-RNF06-1"],
                "photo_data": _sample_png_data_url(),
            },
            headers={"Idempotency-Key": str(uuid4())},
        )
        assert p1.status_code == 201
        part1_id = p1.json()["id"]

        p2 = client.post(
            "/parts",
            json={
                "manufacturer_code": "PST-RNF06",
                "name": "Pastilha dianteira RNF06",
                "category": "Freios",
            },
            headers={"Idempotency-Key": str(uuid4())},
        )
        assert p2.status_code == 201
        part2_id = p2.json()["id"]

        p3 = client.post(
            "/parts",
            json={
                "manufacturer_code": "INA-RNF06",
                "name": "Correia descontinuada RNF06",
                "category": "Motor",
            },
            headers={"Idempotency-Key": str(uuid4())},
        )
        assert p3.status_code == 201
        part3_id = p3.json()["id"]

        assert (
            client.patch(
                f"/parts/{part3_id}",
                json={"status": "inactive"},
                headers={"Idempotency-Key": str(uuid4())},
            ).status_code
            == 200
        )
        assert (
            client.post(
                f"/parts/{part1_id}/vehicle-applications",
                json={"brand": "Fiat", "model": "Uno", "year": "2015"},
                headers={"Idempotency-Key": str(uuid4())},
            ).status_code
            == 201
        )
        assert (
            client.post(
                f"/parts/{part1_id}/stock-entries",
                json={"quantity": 10, "entry_date": today, "unit_cost": "25.00"},
                headers={"Idempotency-Key": str(uuid4())},
            ).status_code
            == 201
        )
        assert (
            client.post(
                f"/parts/{part2_id}/stock-entries",
                json={"quantity": 5, "entry_date": today, "unit_cost": "40.00"},
                headers={"Idempotency-Key": str(uuid4())},
            ).status_code
            == 201
        )
        assert (
            client.post(
                f"/parts/{part1_id}/stock-exits",
                json={"quantity": 2, "exit_date": today, "reason": "Avaria na embalagem"},
                headers={"Idempotency-Key": str(uuid4())},
            ).status_code
            == 201
        )
        assert (
            client.post(
                f"/parts/{part1_id}/stock-adjustments",
                json={"quantity_delta": 1, "justification": "Conferência física"},
                headers={"Idempotency-Key": str(uuid4())},
            ).status_code
            == 201
        )
        sale1 = client.post(
            "/sales",
            json={
                "channel": "counter",
                "items": [
                    {"part_id": part1_id, "quantity": 3, "unit_price": "45.00"},
                    {"part_id": part2_id, "quantity": 1, "unit_price": "80.00"},
                ],
            },
            headers={"Idempotency-Key": str(uuid4())},
        )
        assert sale1.status_code == 201

        sale2 = client.post(
            "/sales",
            json={
                "channel": "mercado_livre",
                "items": [{"part_id": part2_id, "quantity": 2, "unit_price": "82.00"}],
            },
            headers={"Idempotency-Key": str(uuid4())},
        )
        assert sale2.status_code == 201
        sale2_id = sale2.json()["id"]
        assert (
            client.post(
                f"/sales/{sale2_id}/cancellation",
                headers={"Idempotency-Key": str(uuid4())},
            ).status_code
            == 200
        )

        photo_response = client.get(f"/parts/{part1_id}/photo")
        assert photo_response.status_code == 200
        photo_bytes = photo_response.content

    return {"FLT-RNF06": part1_id, "PST-RNF06": part2_id, "INA-RNF06": part3_id}, photo_bytes


def _read_balances_and_photo(
    database_url: str, part_ids: dict[str, str], photo_part_id: str
) -> tuple[dict[str, int], bytes]:
    with TestClient(create_app(Settings(_env_file=None, database_url=database_url))) as client:
        balances: dict[str, int] = {}
        for code, part_id in part_ids.items():
            resp = client.get(f"/parts/{part_id}/stock-balance")
            if resp.status_code != 200:
                raise BackupRestoreError(f"Falha ao consultar saldo restaurado de {code}.")
            balances[code] = int(resp.json()["stock_balance"])
        photo_resp = client.get(f"/parts/{photo_part_id}/photo")
        if photo_resp.status_code != 200:
            raise BackupRestoreError("Foto da peça não foi recuperada após a restauração.")
        return balances, photo_resp.content


def run_restore_drill(
    admin_database_url: str,
    passphrase: str,
    *,
    docker_container: str | None = None,
    output_dir: Path | None = None,
) -> RestoreDrillReport:
    url = make_url(admin_database_url)
    if url.host not in {"localhost", "127.0.0.1"} or url.database != "tsi_us03_test":
        raise ValueError("Use somente o PostgreSQL local descartável tsi_us03_test.")

    suffix = uuid4().hex[:10]
    source_db = f"tsi_rnf06_src_{suffix}"
    restored_db = f"tsi_rnf06_dst_{suffix}"
    admin_engine = create_engine(url, isolation_level="AUTOCOMMIT")

    with admin_engine.connect() as conn:
        conn.execute(text(f'CREATE DATABASE "{source_db}"'))
        conn.execute(text(f'CREATE DATABASE "{restored_db}"'))

    source_url = url.set(database=source_db).render_as_string(hide_password=False)
    restored_url = url.set(database=restored_db).render_as_string(hide_password=False)

    try:
        part_ids, source_photo = _populate_sample_store(source_url)
        counts_source = _table_counts(source_url)
        balances_source, _ = _read_balances_and_photo(source_url, part_ids, part_ids["FLT-RNF06"])

        with tempfile.TemporaryDirectory() as tmp_dir:
            target_dir = output_dir or Path(tmp_dir)
            timestamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
            archive_path = target_dir / f"tsi-pecas-{timestamp}.dump.gpg"

            start = time.perf_counter()
            create_encrypted_backup(
                source_url,
                archive_path,
                passphrase,
                docker_container=docker_container,
            )
            restore_encrypted_backup(
                restored_url,
                archive_path,
                passphrase,
                docker_container=docker_container,
            )
            counts_restored = _table_counts(restored_url)
            balances_restored, restored_photo = _read_balances_and_photo(
                restored_url, part_ids, part_ids["FLT-RNF06"]
            )
            elapsed = round(time.perf_counter() - start, 3)
            size_bytes = archive_path.stat().st_size

        return RestoreDrillReport(
            elapsed_seconds=elapsed,
            rto_limit_seconds=RTO_LIMIT_SECONDS,
            encrypted_size_bytes=size_bytes,
            table_counts_source=counts_source,
            table_counts_restored=counts_restored,
            balances_source=balances_source,
            balances_restored=balances_restored,
            photo_restored_matches=(source_photo == restored_photo and len(restored_photo) > 0),
        )
    finally:
        with admin_engine.connect() as conn:
            conn.execute(text(f'DROP DATABASE IF EXISTS "{source_db}" WITH (FORCE)'))
            conn.execute(text(f'DROP DATABASE IF EXISTS "{restored_db}" WITH (FORCE)'))
        admin_engine.dispose()


def main() -> None:
    parser = argparse.ArgumentParser(description="Backup criptografado e restauração (RNF06).")
    sub = parser.add_subparsers(dest="command", required=True)

    backup_cmd = sub.add_parser("backup", help="Exporta e criptografa o banco PostgreSQL.")
    backup_cmd.add_argument("--output", type=Path, required=True)
    backup_cmd.add_argument("--docker-container", default=None)

    restore_cmd = sub.add_parser("restore", help="Descriptografa e restaura um backup PostgreSQL.")
    restore_cmd.add_argument("--input", type=Path, required=True)
    restore_cmd.add_argument("--docker-container", default=None)

    drill_cmd = sub.add_parser("drill", help="Executa ensaio completo em banco descartável.")
    drill_cmd.add_argument("--docker-container", default=None)
    drill_cmd.add_argument("--report-out", type=Path, default=None)

    args = parser.parse_args()
    if args.command == "backup":
        create_encrypted_backup(
            os.environ.get("BACKUP_DATABASE_URL", ""),
            args.output,
            os.environ.get("BACKUP_PASSPHRASE", ""),
            docker_container=args.docker_container,
        )
    elif args.command == "restore":
        restore_encrypted_backup(
            os.environ.get("RESTORE_DATABASE_URL", ""),
            args.input,
            os.environ.get("BACKUP_PASSPHRASE", ""),
            docker_container=args.docker_container,
        )
    elif args.command == "drill":
        report = run_restore_drill(
            os.environ["US03_TEST_DATABASE_URL"],
            os.environ.get("BACKUP_PASSPHRASE", "ensaio-local-rnf06"),
            docker_container=args.docker_container,
        )
        payload = json.dumps(asdict(report), ensure_ascii=False, indent=2)
        if args.report_out:
            args.report_out.parent.mkdir(parents=True, exist_ok=True)
            args.report_out.write_text(payload, encoding="utf-8")
        print(payload)


if __name__ == "__main__":
    main()
