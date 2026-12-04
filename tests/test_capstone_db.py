
"""Area B - Shop database. Read-only. Rules authored by me."""

import sqlite3
from pathlib import Path

import pytest

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "shop.db"


@pytest.fixture
def db():
    """Open the database in read-only mode and always close the connection."""
    connection = sqlite3.connect(
        f"file:{DB_PATH}?mode=ro",
        uri=True,
    )

    try:
        yield connection
    finally:
        connection.close()


REFERENCE_PAIRS = [
    pytest.param(
        "order_items",
        "product_id",
        "products",
        "id",
        id="order_items.product_id",
    ),
    pytest.param(
        "order_items",
        "order_id",
        "orders",
        "id",
        id="order_items.order_id",
    ),
    pytest.param(
        "orders",
        "customer_id",
        "customers",
        "id",
        id="orders.customer_id",
        marks=pytest.mark.xfail(
            strict=True,
            reason=(
                "DEFECT-F1: orders 1/24/48 reference customer_id "
                "9003/9002/9001; customers contains ids 1-30 only. "
                "No FOREIGN KEY declared. See failure table F1."
            ),
        ),
    ),
]


@pytest.mark.parametrize(
    "child_table, child_col, parent_table, parent_col",
    REFERENCE_PAIRS,
)
def test_references_resolve(
    db, child_table, child_col, parent_table, parent_col
):
    query = (
        f"SELECT COUNT(*) FROM {child_table} "
        f"WHERE {child_col} NOT IN "
        f"(SELECT {parent_col} FROM {parent_table})"
    )

    count = db.execute(query).fetchone()[0]

    assert count == 0, (
        f"{count} orphaned rows: "
        f"{child_table}.{child_col} -> "
        f"{parent_table}.{parent_col}"
    )


NUMERIC_PAIRS = [
    pytest.param(
        "products",
        "price",
        id="products.price",
    ),
    pytest.param(
        "products",
        "stock",
        id="products.stock",
    ),
    pytest.param(
        "order_items",
        "quantity",
        id="order_items.quantity",
        marks=pytest.mark.xfail(
            strict=True,
            reason=(
                "DEFECT-F2: item 110 (quantity -2, order 46 pending) "
                "and item 130 (quantity -1, order 52 cancelled). "
                "No CHECK constraint. See failure table F2."
            ),
        ),
    ),
    pytest.param(
        "order_items",
        "unit_price",
        id="order_items.unit_price",
    ),
    pytest.param(
        "orders",
        "total",
        id="orders.total",
    ),
]


@pytest.mark.parametrize("table, column", NUMERIC_PAIRS)
def test_no_negative_values(db, table, column):
    query = (
        f"SELECT COUNT(*) FROM {table} "
        f"WHERE {column} < 0"
    )

    count = db.execute(query).fetchone()[0]

    assert count == 0, (
        f"{count} negative values in {table}.{column}"
    )
