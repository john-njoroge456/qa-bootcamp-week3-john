import pytest


@pytest.mark.xfail(strict=True, reason="Known data defect: order 57 total is 477.9 but its items add up to 467.9")
def test_every_order_total_matches_its_items(db):
    query = """
      SELECT orders.id, orders.total,
       ROUND(SUM(order_items.quantity * order_items.unit_price), 2) AS items_total,
       ROUND(orders.total - SUM(order_items.quantity * order_items.unit_price), 2) AS difference
        FROM orders
        JOIN order_items ON order_items.order_id = orders.id
        GROUP BY orders.id
        HAVING ROUND(orders.total, 2) != items_total
    """
    rows = db.execute(query).fetchall()
    bad_order_ids = []
    for row in rows:
        bad_order_ids.append(row[0])

    assert rows == [
    ], f"Orders whose total does not match their items: {bad_order_ids}"


def test_every_order_item_points_to_a_real_product(db):
    query = """
        SELECT order_items.id, order_items.product_id
        FROM order_items
        LEFT JOIN products ON products.id = order_items.product_id
        WHERE products.id IS NULL
    """
    rows = db.execute(query).fetchall()
    assert rows == [
    ], f"Order items pointing to a missing product (item id, product id): {rows}"
    assert rows == []
