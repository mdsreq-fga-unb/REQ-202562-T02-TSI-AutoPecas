from app.core.errors import DomainError

MAX_STOCK_BALANCE = 2_147_483_647


def ensure_stock_capacity(balance: int, field: str, part_name: str) -> None:
    if balance > MAX_STOCK_BALANCE:
        raise DomainError(
            f'O saldo de "{part_name}" ultrapassaria o limite de {MAX_STOCK_BALANCE} unidades.',
            fields={field: "Informe uma quantidade que mantenha o saldo dentro do limite."},
        )
