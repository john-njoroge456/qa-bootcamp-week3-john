-- Rule 1: every order belongs to a customer that exists
SELECT o.* FROM orders o LEFT JOIN customers c ON c.id = o.customer_id WHERE c.id IS NULL;

-- Rule 2: no two customers share an email address
SELECT email, COUNT(*) FROM customers GROUP BY email HAVING COUNT(*) > 1;
-- Rule 2 follow-up: which customers share an email
SELECT id, name, email
FROM customers
WHERE email IN (SELECT email FROM customers GROUP BY email HAVING COUNT(*) > 1)
ORDER BY email;

-- Rule 3: every order item has a quantity of at least 1
SELECT * FROM order_items WHERE quantity < 1 OR quantity IS NULL;
-- Rule 4: no product has negative stock
SELECT * FROM products WHERE stock < 0;
-- Rule 5: every order has at least one item
SELECT o.* FROM orders o LEFT JOIN order_items oi ON oi.order_id = o.id WHERE oi.id IS NULL;