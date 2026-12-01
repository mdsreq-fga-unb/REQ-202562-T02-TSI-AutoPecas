"""Verificação integrada dos três momentos de falha do RNF02 sobre o mesmo saldo."""

from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError

from app.core.clock import store_today
from app.core.config import Settings
from app.main import create_app
from app.repositories.sales import SaleRepository
from app.repositories.stock import StockRepository


def _counts_and_balance(database_url: str, part_id: str) -> tuple[dict[str, int], int]:
    engine = create_engine(database_url)
    try:
        with engine.connect() as conn:
            counts = {
                table: int(conn.scalar(text(f"SELECT count(*) FROM {table}")) or 0)
                for table in ("parts", "stock_movements", "sales", "sale_items")
            }
            balance = int(
                conn.scalar(
                    text("SELECT stock_balance FROM parts WHERE id = :part_id"),
                    {"part_id": part_id.replace("-", "") if "sqlite" in database_url else part_id},
                )
                or 0
            )
            return counts, balance
    finally:
        engine.dispose()


def _balance_via_api(client: TestClient, part_id: str) -> int:
    resp = client.get(f"/parts/{part_id}/stock-balance")
    assert resp.status_code == 200
    return int(resp.json()["stock_balance"])


def test_rnf02_pre_send_and_rejection_leave_zero_side_effects(client: TestClient) -> None:
    today = store_today().isoformat()
    created = client.post(
        "/parts",
        json={"manufacturer_code": "RNF02-PRE", "name": "Bomba d'água", "category": "Motor"},
        headers={"Idempotency-Key": str(uuid4())},
    )
    assert created.status_code == 201
    part_id = created.json()["id"]

    # Requisição bloqueada antes do processamento por ausência de chave idempotente
    missing_key = client.post(
        f"/parts/{part_id}/stock-entries",
        json={"quantity": 5, "entry_date": today, "unit_cost": "30.00"},
    )
    assert missing_key.status_code in {400, 422}
    assert _balance_via_api(client, part_id) == 0

    # Operações rejeitadas por regra de negócio não alteram saldo nem gravam movimentos/vendas
    assert (
        client.post(
            f"/parts/{part_id}/stock-exits",
            json={"quantity": 1, "exit_date": today, "reason": "Teste sem saldo"},
            headers={"Idempotency-Key": str(uuid4())},
        ).status_code
        == 422
    )
    assert (
        client.post(
            f"/parts/{part_id}/stock-adjustments",
            json={"quantity_delta": -1, "justification": "Ajuste inválido"},
            headers={"Idempotency-Key": str(uuid4())},
        ).status_code
        == 422
    )
    assert (
        client.post(
            "/sales",
            json={
                "channel": "counter",
                "items": [{"part_id": part_id, "quantity": 1, "unit_price": "50.00"}],
            },
            headers={"Idempotency-Key": str(uuid4())},
        ).status_code
        == 422
    )

    counts, _ = _counts_and_balance(client.database_url, part_id)
    assert counts == {"parts": 1, "stock_movements": 0, "sales": 0, "sale_items": 0}
    assert _balance_via_api(client, part_id) == 0


def test_rnf02_mid_processing_failure_rolls_back_and_retry_applies_once(
    client: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    today = store_today().isoformat()
    part = client.post(
        "/parts",
        json={"manufacturer_code": "RNF02-MID", "name": "Vela ignição", "category": "Elétrica"},
        headers={"Idempotency-Key": str(uuid4())},
    ).json()
    part_id = part["id"]

    entry_key = str(uuid4())
    entry_body = {"quantity": 8, "entry_date": today, "unit_cost": "18.00"}

    def boom_entry(*_args, **_kwargs):
        raise OperationalError("INSERT", {}, Exception("queda de conexão durante a transação"))

    with monkeypatch.context() as m:
        m.setattr(StockRepository, "remember", boom_entry)
        failed_entry = client.post(
            f"/parts/{part_id}/stock-entries",
            json=entry_body,
            headers={"Idempotency-Key": entry_key},
        )
        assert failed_entry.status_code == 503
        assert "INSERT" not in failed_entry.text

    assert _balance_via_api(client, part_id) == 0
    counts_after_rollback, _ = _counts_and_balance(client.database_url, part_id)
    assert counts_after_rollback["stock_movements"] == 0

    # Reconexão e reenvio com a mesma chave efetiva a entrada exatamente uma vez
    recovered_entry = client.post(
        f"/parts/{part_id}/stock-entries",
        json=entry_body,
        headers={"Idempotency-Key": entry_key},
    )
    assert recovered_entry.status_code == 201
    assert _balance_via_api(client, part_id) == 8

    # Mesmo cenário durante o processamento de uma venda
    sale_key = str(uuid4())
    sale_body = {
        "channel": "mercado_livre",
        "items": [{"part_id": part_id, "quantity": 3, "unit_price": "35.00"}],
    }

    def boom_sale(*_args, **_kwargs):
        raise OperationalError("INSERT", {}, Exception("falha antes do commit da venda"))

    with monkeypatch.context() as m:
        m.setattr(SaleRepository, "remember", boom_sale)
        failed_sale = client.post("/sales", json=sale_body, headers={"Idempotency-Key": sale_key})
        assert failed_sale.status_code == 503
        assert "INSERT" not in failed_sale.text

    assert _balance_via_api(client, part_id) == 8
    counts_mid_sale, _ = _counts_and_balance(client.database_url, part_id)
    assert counts_mid_sale["sales"] == 0

    recovered_sale = client.post("/sales", json=sale_body, headers={"Idempotency-Key": sale_key})
    assert recovered_sale.status_code == 201
    assert _balance_via_api(client, part_id) == 5


def test_rnf02_post_commit_lost_response_across_operational_cycle_never_duplicates_balance(
    client: TestClient,
) -> None:
    """Simula perda da resposta após gravação em cada escrita seguida de reenvio em nova conexão."""
    today = store_today().isoformat()
    db_url = client.database_url

    create_key = str(uuid4())
    part_body = {
        "manufacturer_code": "RNF02-POST",
        "name": "Amortecedor dianteiro",
        "category": "Suspensão",
    }
    first_part = client.post("/parts", json=part_body, headers={"Idempotency-Key": create_key})
    assert first_part.status_code == 201
    part_id = first_part.json()["id"]

    # Reabre nova instância da API (simulando queda na entrega da resposta e reconexão do cliente)
    with TestClient(create_app(Settings(_env_file=None, database_url=db_url))) as reconnected:
        retry_part = reconnected.post(
            "/parts", json=part_body, headers={"Idempotency-Key": create_key}
        )
        assert retry_part.status_code == 201
        assert retry_part.json()["id"] == part_id

        # 1) Entrada +10 confirmada no banco, resposta perdida -> reenvio mantém saldo = 10
        entry_key = str(uuid4())
        entry_body = {"quantity": 10, "entry_date": today, "unit_cost": "120.00"}
        e1 = client.post(
            f"/parts/{part_id}/stock-entries",
            json=entry_body,
            headers={"Idempotency-Key": entry_key},
        )
        e2 = reconnected.post(
            f"/parts/{part_id}/stock-entries",
            json=entry_body,
            headers={"Idempotency-Key": entry_key},
        )
        assert e1.status_code == 201 and e2.status_code == 201
        assert e1.json() == e2.json()
        assert _balance_via_api(reconnected, part_id) == 10

        # 2) Saída manual -2 confirmada no banco, resposta perdida -> reenvio mantém saldo = 8
        exit_key = str(uuid4())
        exit_body = {"quantity": 2, "exit_date": today, "reason": "Peça com defeito"}
        x1 = client.post(
            f"/parts/{part_id}/stock-exits",
            json=exit_body,
            headers={"Idempotency-Key": exit_key},
        )
        x2 = reconnected.post(
            f"/parts/{part_id}/stock-exits",
            json=exit_body,
            headers={"Idempotency-Key": exit_key},
        )
        assert x1.status_code == 201 and x2.status_code == 201
        assert x1.json() == x2.json()
        assert _balance_via_api(reconnected, part_id) == 8

        # 3) Ajuste +1 confirmado no banco, resposta perdida -> reenvio mantém saldo = 9
        adj_key = str(uuid4())
        adj_body = {"quantity_delta": 1, "justification": "Unidade encontrada"}
        a1 = client.post(
            f"/parts/{part_id}/stock-adjustments",
            json=adj_body,
            headers={"Idempotency-Key": adj_key},
        )
        a2 = reconnected.post(
            f"/parts/{part_id}/stock-adjustments",
            json=adj_body,
            headers={"Idempotency-Key": adj_key},
        )
        assert a1.status_code == 201 and a2.status_code == 201
        assert a1.json() == a2.json()
        assert _balance_via_api(reconnected, part_id) == 9

        # 4) Venda -4 confirmada no banco, resposta perdida -> reenvio mantém saldo = 5
        sale_key = str(uuid4())
        sale_body = {
            "channel": "counter",
            "items": [{"part_id": part_id, "quantity": 4, "unit_price": "210.00"}],
        }
        s1 = client.post("/sales", json=sale_body, headers={"Idempotency-Key": sale_key})
        s2 = reconnected.post("/sales", json=sale_body, headers={"Idempotency-Key": sale_key})
        assert s1.status_code == 201 and s2.status_code == 201
        assert s1.json() == s2.json()
        assert _balance_via_api(reconnected, part_id) == 5
        sale_id = s1.json()["id"]

        # 5) Cancelamento +4 confirmado no banco, resposta perdida -> reenvio mantém saldo = 9
        cancel_key = str(uuid4())
        c1 = client.post(f"/sales/{sale_id}/cancellation", headers={"Idempotency-Key": cancel_key})
        c2 = reconnected.post(
            f"/sales/{sale_id}/cancellation", headers={"Idempotency-Key": cancel_key}
        )
        assert c1.status_code == 200 and c2.status_code == 200
        assert c1.json() == c2.json()
        assert _balance_via_api(reconnected, part_id) == 9

    counts, _ = _counts_and_balance(db_url, part_id)
    assert counts == {"parts": 1, "stock_movements": 3, "sales": 1, "sale_items": 1}
