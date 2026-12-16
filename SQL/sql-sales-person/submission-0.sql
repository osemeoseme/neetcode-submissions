-- Write your query below
SELECT
    sp.name
FROM sales_person AS sp
WHERE NOT EXISTS (
    SELECT 1
    FROM orders AS o
    INNER JOIN company AS c ON o.com_id = c.com_id
    WHERE o.sales_id = sp.sales_id
        AND c.name = 'CRIMSON'
);