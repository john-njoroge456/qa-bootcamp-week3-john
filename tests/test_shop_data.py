import pytest


@pytest.mark.xfail(strict=True,
                   reason="Known data defect: orders 1, 24 and 48 belong to customers 9001-9003, which do not exist")
def test_every_order_has_a_customer(db):
    rows = db.execute(
        "SELECT o.* FROM orders o "
        "LEFT JOIN customers c ON c.id = o.customer_id "
        "WHERE c.id IS NULL"
    ).fetchall()
    assert rows == [], f"{len(rows)} orders have no customer: {rows}"


@pytest.mark.xfail(strict=True, reason="Known data defect: faraji.bello@ and neema.achola@ are each used by 2 customers")
def test_no_two_customers_share_an_email(db):
    rows = db.execute(
        "SELECT email, COUNT(*) FROM customers "
        "GROUP BY email HAVING COUNT(*) > 1"
    ).fetchall()
    assert rows == [], f"{len(rows)} emails are shared: {rows}"


@pytest.mark.xfail(strict=True, reason="Known data defect: order items 77, 110, 130 and 135 have quantities 0, -2, -1 and 0")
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


@pytest.mark.xfail(strict=True, reason="Known data defect: orders 11 and 36 have no items")
def test_every_order_has_at_least_one_item(db):
    rows = db.execute(
        "SELECT o.* FROM orders o "
        "LEFT JOIN order_items oi ON oi.order_id = o.id "
        "WHERE oi.id IS NULL"
    ).fetchall()
    assert rows == [], f"{len(rows)} orders have no items: {rows}"
