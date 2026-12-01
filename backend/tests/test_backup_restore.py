"""Testes de backup criptografado e restauração verificada do PostgreSQL (RNF06)."""

import os
import shutil
from pathlib import Path

import pytest

from tools.backup_restore import (
    BackupRestoreError,
    create_encrypted_backup,
    restore_encrypted_backup,
    run_restore_drill,
)


def _gpg_available() -> bool:
    if shutil.which("gpg"):
        return True
    git_bin = shutil.which("git")
    if git_bin:
        candidate = Path(git_bin).resolve().parents[1] / "usr" / "bin" / "gpg.exe"
        return candidate.exists()
    return False


def _pg_drill_kwargs() -> dict[str, str | None]:
    if shutil.which("pg_dump") and shutil.which("pg_restore"):
        return {"docker_container": None}
    return {"docker_container": os.environ.get("TSI_PG_DOCKER_CONTAINER", "tsi-us03-test-db")}


def test_backup_rejects_empty_passphrase(tmp_path: Path) -> None:
    with pytest.raises(BackupRestoreError, match="senha"):
        create_encrypted_backup(
            "postgresql://tsi:secret@127.0.0.1:55433/tsi_us03_test",
            tmp_path / "backup.dump.gpg",
            "   ",
        )


def test_restore_drill_rejects_non_disposable_database() -> None:
    with pytest.raises(ValueError, match="tsi_us03_test"):
        run_restore_drill(
            "postgresql+psycopg://user:pass@db.example.com:5432/production",
            "senha-forte-de-teste",
        )


def test_full_encrypted_backup_and_restore_preserves_counts_balances_and_photos_within_rto(
    tmp_path: Path,
) -> None:
    database_url = os.environ.get("US03_TEST_DATABASE_URL")
    if not database_url:
        pytest.skip("Defina US03_TEST_DATABASE_URL para executar o ensaio em PostgreSQL.")
    if not _gpg_available():
        pytest.skip("GPG não encontrado no ambiente para criptografia AES-256.")

    report = run_restore_drill(
        database_url,
        "senha-ensaio-rnf06-tsi-pecas",
        output_dir=tmp_path,
        **_pg_drill_kwargs(),
    )

    assert report.elapsed_seconds <= report.rto_limit_seconds
    assert report.rto_limit_seconds == 8 * 3600
    assert report.encrypted_size_bytes > 0
    assert report.table_counts_source == report.table_counts_restored
    assert report.table_counts_restored["parts"] == 3
    assert report.table_counts_restored["stock_movements"] == 4
    assert report.table_counts_restored["sales"] == 2
    assert report.balances_source == report.balances_restored
    assert report.photo_restored_matches is True

    encrypted_files = list(tmp_path.glob("*.dump.gpg"))
    assert len(encrypted_files) == 1
    raw_bytes = encrypted_files[0].read_bytes()
    assert not raw_bytes.startswith(b"PGDMP")
    assert b"FLT-RNF06" not in raw_bytes

    with pytest.raises(BackupRestoreError, match="descriptograf"):
        restore_encrypted_backup(
            database_url,
            encrypted_files[0],
            "senha-incorreta",
            **_pg_drill_kwargs(),
        )
