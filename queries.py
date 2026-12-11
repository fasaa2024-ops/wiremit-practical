import sqlite3
conn= sqlite3.connect('wiremit.db')
cursor = conn.cursor()

print("=======================================================")
print("QUERY A TRANSFERS OLDER THAN 1 HOUR")
print("=======================================================")
query_a = """
SELECT t.id, c.full_name, r.full_name,t.amount, t.created_at
From transfers t
JOIN customers c ON t.customer_id =c.id
JOIN recipients r ON t.recipient_id = r.id
WHERE t.status= 'PENDING'
 AND t.created_at < datetime('now', '-1 hour')
 """
cursor.execute(query_a)
rows_a = cursor.fetchall()
if not rows_a:
    print("NO RESULT FOUND")
else:
 for row in rows_a:
    print(row)


print("=======================================================")
print("QUERY B TOTAL AMOUNT AND FEES PER CUSTOMER THIS MONTH")
print("=======================================================")
query_b = """

SELECT c.full_name, SUM(t.amount),SUM(t.fee)
FROM  customers c
JOIN transfers t ON c.id = t.created_at = strftime('%Y-%m', t.created_at) = strftime('%Y-%m', 'now')
GROUP BY c.id
ORDER BY SUM(t.amount)DESC
"""


print("=======================================================")
print("QUERY C CUSTOMERS WHO HAVE NEVER MADE A TRANSFER")
print("=======================================================")
query_c = """
SELECT c.id, c.full_name, c.email
FROM customers c
LEFT JOIN transfers t ON c.id = t.customer_id
WHERE t.id IS NULL
"""
