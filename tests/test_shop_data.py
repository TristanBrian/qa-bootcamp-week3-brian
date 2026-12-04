import pytest


@pytest.mark.xfail(
    reason=(
        "DEFECT-F1: Orders 1, 24 and 48 reference customer IDs "
        "9003, 9002 and 9001, which do not exist in customers. "
        "Verified using a LEFT JOIN against the database."
    ),
    strict=True,
)
def test_every_order_has_a_customer(db):
    query = """
        SELECT orders.id
        FROM orders
        LEFT JOIN customers
            ON orders.customer_id = customers.id
        WHERE customers.id IS NULL;
    """

    cursor = db.execute(query)
    violations = cursor.fetchall()

    print(f"\nOrphan orders found: {len(violations)}")

    assert len(violations) == 0


@pytest.mark.xfail(
    reason=(
        "DEFECT-F5: Duplicate customer emails found for IDs "
        "10 and 29, and IDs 6 and 22. The README identifies "
        "unique customer emails as a data-integrity rule."
    ),
    strict=True,
)
def test_no_duplicate_customer_emails(db):
    query = """
        SELECT email, COUNT(*)
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1;
    """

    cursor = db.execute(query)
    violations = cursor.fetchall()

    print(f"\nDuplicate email groups found: {len(violations)}")

    assert len(violations) == 0