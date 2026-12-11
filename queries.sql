SELECT
t.id AS transfer_id
c.full_name AS customer_name,
r.full_name AS recipient_name,
t.amount,
t.created_at
FROM transfers t
JOIN customers c On t.customer_id = c.id
JOIN recipient r On t.recipient_id = r.id
where t.status = 'PENDING'
AND t.created_at < datetime('now', '1 hour')
ORDER BY t.created_at ASC

--QUERY B
c.id AS customer_name,
c.full_name AS customer_name,
COUNT(t.id) AS transfer_count,
COALESCE(SUM(t.amount), 0) AS total_amount,
COALESCE(SUM(t.fee), 0) AS total_fees,

FROM customers c
LEFT JOIN transfers t
ON t.customer_id = c.id
AND strftime(%Y, t.created_at) = strftime(%Y, now)
AND strftime(%m,t.created_at) = strftime(%m, now)
GROUP BY c.id, c.full_name 
ORDER BYtotal_amount DESC;

--QUERY C never sent transfers
SELECT 
c.id,
c.full_name,
c.email
FROM customers c
LEFT JOIN transfers t ON t.customer_id = c.id
WHERE t.id IS NULL;
