"""Verificação integrada das regras que alteram o saldo (Refs #86).

Complementa o ciclo operacional (#93) com saída manual, limites de saída e de ajuste
e cancelamento após outras movimentações, e a verificação do RNF02 (#82) com a falha
durante a gravação de saída, ajuste e cancelamento.

Estes testes foram escritos depois das implementações das US08, US09, US10, US12,
US15 e US16. Eles verificam o comportamento conjunto do saldo e não constituem
evidência retroativa de TDD dessas histórias.
"""

from uuid import uuid4

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError

from app.repositories.sales import SaleRepository
from app.repositories.stock import StockRepository
from tests.test_part_imports import submit, workbook_data
from tests.test_part_search import create_part
from tests.test_sale_cancellations import cancel
from tests.test_sales import balance, item, sell
from tests.test_stock_adjustments import adjust
from tests.test_stock_entries import enter
from tests.test_stock_exits import leave

# Saldo esperado a partir do histórico: entradas e ajustes somam, saídas subtraem
# e somente vendas não canceladas mantêm a baixa.
BALANCE_FROM_HISTORY = text(
    "select p.stock_balance,"
    " coalesce((select sum(case m.movement_type when 'exit' then -m.quantity"
    " else m.quantity end) from stock_movements m where m.part_id = p.id), 0)"
    " - coalesce((select sum(i.quantity) from sale_items i"
    " join sales s on s.id = i.sale_id"
    " where i.part_id = p.id and s.status = 'registered'), 0)"
    " from parts p"
)


def assert_balances_match_history(client):
    engine = create_engine(client.database_url)
    with engine.connect() as connection:
        rows = connection.execute(BALANCE_FROM_HISTORY).all()
    engine.dispose()
    assert rows
    assert all(stored == derived for stored, derived in rows), rows


def imported_part(client, code):
    assert submit(client, workbook_data([[code, "Pastilha", "Freios"]])).status_code == 201
    parts = client.get("/parts", params={"limit": 100}).json()["items"]
    return next(part for part in parts if part["manufacturer_code"] == code)


def test_operations_share_one_consistent_balance(client):
    registered = create_part(client)
    imported = imported_part(client, f"IMP-{uuid4().hex[:8]}")
    assert (balance(client, registered), balance(client, imported)) == (0, 0)

    assert enter(client, registered["id"], quantity=10).status_code == 201
    assert enter(client, imported["id"], quantity=5).status_code == 201
    assert (balance(client, registered), balance(client, imported)) == (10, 5)

    assert leave(client, registered["id"], quantity=2).status_code == 201
    assert balance(client, registered) == 8
    assert leave(client, registered["id"], quantity=9).status_code == 422
    assert balance(client, registered) == 8

    assert adjust(client, registered["id"], quantity_delta=2).status_code == 201
    assert balance(client, registered) == 10
    assert adjust(client, registered["id"], quantity_delta=-1).status_code == 201
    assert balance(client, registered) == 9
    assert adjust(client, registered["id"], quantity_delta=-10).status_code == 422
    assert balance(client, registered) == 9

    blocked = sell(client, [item(registered, 10), item(imported, 1)])
    assert blocked.status_code == 422
    assert (balance(client, registered), balance(client, imported)) == (9, 5)

    sale = sell(client, [item(registered, 3), item(imported, 2)])
    assert sale.status_code == 201
    assert (balance(client, registered), balance(client, imported)) == (6, 3)
    assert_balances_match_history(client)

    assert leave(client, registered["id"], quantity=1).status_code == 201
    assert adjust(client, imported["id"], quantity_delta=1).status_code == 201
    assert (balance(client, registered), balance(client, imported)) == (5, 4)

    assert cancel(client, sale.json()["id"]).status_code == 200
    assert (balance(client, registered), balance(client, imported)) == (8, 6)
    assert cancel(client, sale.json()["id"]).status_code == 409
    assert (balance(client, registered), balance(client, imported)) == (8, 6)
    assert_balances_match_history(client)


def fail_once(monkeypatch, repository, method):
    original = getattr(repository, method)
    calls = []

    def flaky(self, *args):
        calls.append(args)
        if len(calls) == 1:
            raise OperationalError("insert", {}, Exception("falha simulada"))
        return original(self, *args)

    monkeypatch.setattr(repository, method, flaky)


@pytest.mark.parametrize(
    ("repository", "method", "send", "expected_balance"),
    [
        (StockRepository, "remember_exit", lambda c, p, k: leave(c, p["id"], key=k), 7),
        (
            StockRepository,
            "remember_adjustment",
            lambda c, p, k: adjust(c, p["id"], quantity_delta=-4, key=k),
            6,
        ),
    ],
    ids=["saida", "ajuste"],
)
def test_resend_after_failure_applies_operation_once(
    client, monkeypatch, repository, method, send, expected_balance
):
    part = create_part(client)
    assert enter(client, part["id"], quantity=10).status_code == 201
    fail_once(monkeypatch, repository, method)
    key = str(uuid4())

    assert send(client, part, key).status_code == 503
    assert balance(client, part) == 10

    first = send(client, part, key)
    second = send(client, part, key)
    assert first.status_code == second.status_code == 201
    assert second.json() == first.json()
    assert balance(client, part) == expected_balance
    assert_balances_match_history(client)


def test_resend_after_failed_cancellation_reverts_once(client, monkeypatch):
    first_part, second_part = create_part(client), create_part(client)
    for part in (first_part, second_part):
        assert enter(client, part["id"], quantity=10).status_code == 201
    sale = sell(client, [item(first_part, 3), item(second_part, 2)]).json()
    fail_once(monkeypatch, SaleRepository, "remember_cancellation")
    key = str(uuid4())

    assert cancel(client, sale["id"], key=key).status_code == 503
    assert client.get(f"/sales/{sale['id']}").json()["status"] == "registered"
    assert (balance(client, first_part), balance(client, second_part)) == (7, 8)

    first = cancel(client, sale["id"], key=key)
    second = cancel(client, sale["id"], key=key)
    assert first.status_code == second.status_code == 200
    assert second.json() == first.json()
    assert (balance(client, first_part), balance(client, second_part)) == (10, 10)
    assert_balances_match_history(client)
