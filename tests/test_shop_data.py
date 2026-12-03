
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
