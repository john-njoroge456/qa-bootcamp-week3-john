def test_every_order_has_a_customer(db):
    rows = db.execute(
        "SELECT o.* FROM orders o "
        "LEFT JOIN customers c ON c.id = o.customer_id "
        "WHERE c.id IS NULL"
    ).fetchall()
    assert rows == [], f"{len(rows)} orders have no customer: {rows}"


def test_no_two_customers_share_an_email(db):
    rows = db.execute(
        "SELECT email, COUNT(*) FROM customers "
        "GROUP BY email HAVING COUNT(*) > 1"
    ).fetchall()
    assert rows == [], f"{len(rows)} emails are shared: {rows}"


def test_every_order_item_has_quantity_of_at_least_1(db):
    rows = db.execute(
        "SELECT * FROM order_items "
        "WHERE quantity < 1 OR quantity IS NULL"
    ).fetchall()
    assert rows == [], f"{len(rows)} order items have quantity below 1: {rows}"


def test_no_product_has_negative_stock(db):
    rows = db.execute(
        "SELECT * FROM products WHERE stock < 0"
    ).fetchall()
    assert rows == [], f"{len(rows)} products have negative stock: {rows}"


def test_every_order_has_at_least_one_item(db):
    rows = db.execute(
        "SELECT o.* FROM orders o "
        "LEFT JOIN order_items oi ON oi.order_id = o.id "
        "WHERE oi.id IS NULL"
    ).fetchall()
    assert rows == [], f"{len(rows)} orders have no items: {rows}"
