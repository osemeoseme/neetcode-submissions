-- Write your query below
SELECT
    name
FROM customers AS c
WHERE NOT EXISTS (
    SELECT 1
    FROM orders AS o WHERE c.id = o.customer_id
)