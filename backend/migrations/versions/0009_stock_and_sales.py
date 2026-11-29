"""Unifica as revisões de ajuste de estoque e registro de venda."""

revision = "0009_stock_and_sales"
down_revision = ("0008_stock_adjustments", "0007_sales")
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
