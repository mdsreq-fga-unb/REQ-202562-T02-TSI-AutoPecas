"""Unifica as revisões de inventário e cancelamento de venda."""

revision = "0010_stock_and_cancellations"
down_revision = ("0009_stock_and_sales", "0008_sale_cancellations")
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
