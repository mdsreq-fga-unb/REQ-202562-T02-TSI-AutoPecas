"""Ciclo operacional do MVP (issue #93): carga, entrada, venda, saldo, bloqueio e cancelamento."""

from uuid import uuid4

from tests.test_part_imports import submit, workbook_data
from tests.test_sale_cancellations import cancel
from tests.test_sales import balance, count, item, sell
from tests.test_stock_adjustments import adjust
from tests.test_stock_entries import enter


def part_by_code(client, code):
    parts = client.get("/parts").json()["items"]
    return next(part for part in parts if part["manufacturer_code"] == code)


def test_operational_cycle_runs_end_to_end_with_sample_data(client):
    # 1. Peça importada pela planilha da carga inicial; o saldo começa em zero.
    imported = submit(
        client,
        workbook_data(
            [
                ["0001", "Filtro de óleo", "1 - Motor, embreagem"],
                ["0002", "Pastilha de freio", "6 - Rodas, freios"],
                ["0003", "Bomba d'água", "1 - Motor, embreagem"],
            ]
        ),
    )
    assert imported.status_code == 201, imported.text
    assert imported.json()["imported_count"] == 3
    oil, pads, pump = (part_by_code(client, code) for code in ("0001", "0002", "0003"))
    assert balance(client, oil) == 0

    # 2. Entrada inicial atualiza o saldo das peças ligadas ao código.
    assert enter(client, oil["id"], quantity=10).status_code == 201
    assert enter(client, pads["id"], quantity=4).status_code == 201
    assert balance(client, oil) == 10
    assert balance(client, pads) == 4

    # 3. Venda baixa o saldo e a consulta mostra o resultado.
    sale = sell(client, [item(oil, 3, "30.00"), item(pads, 1, "80.00")], channel="mercado_livre")
    assert sale.status_code == 201
    assert sale.json()["total"] == "170.00"
    assert balance(client, oil) == 7
    assert balance(client, pads) == 3

    # 4. Venda acima do saldo é recusada por inteiro, sem alterar nenhum saldo.
    sales_before = count(client, "sales")
    blocked = sell(client, [item(oil, 2), item(pads, 9)])
    assert blocked.status_code == 422
    assert blocked.json()["detail"]["items"] == [
        {"part_id": pads["id"], "requested": 9, "stock_balance": 3}
    ]
    assert balance(client, oil) == 7
    assert balance(client, pads) == 3
    assert count(client, "sales") == sales_before

    # 5. Peça sem saldo registrado não vende até o ajuste de inventário (US10).
    assert sell(client, [item(pump, 1)]).status_code == 422
    assert adjust(client, pump["id"], quantity_delta=2).status_code == 201
    assert balance(client, pump) == 2
    assert sell(client, [item(pump, 1)]).status_code == 201
    assert balance(client, pump) == 1

    # 6. Cancelamento devolve as quantidades da venda e não repete a reversão.
    sale_id = sale.json()["id"]
    cancellation = cancel(client, sale_id, key=str(uuid4()))
    assert cancellation.status_code == 200
    assert cancellation.json()["status"] == "cancelled"
    assert balance(client, oil) == 10
    assert balance(client, pads) == 4
    assert cancel(client, sale_id).status_code == 409
    assert balance(client, oil) == 10

    # 7. A peça segue consultável pela busca com o saldo final conferido.
    found = client.get("/parts/search", params={"name": "Filtro"})
    assert found.status_code == 200
    assert [part["manufacturer_code"] for part in found.json()["items"]] == ["0001"]
