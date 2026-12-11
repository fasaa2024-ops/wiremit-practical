
import sqlite3
conn = sqlite3.connect('wiremit.db')
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")
with open('schema.sql', 'r') as file:
    schema_sql = file.read()
    cursor.executescript(schema_sql)

    conn.commit()
    print("DONE! Database created: wiremit.db")

    cursor.execute("SELECT status, COUNT(*) FROM transfers GROUP BY status")
    for row in cursor.fetchall():
        print(row)
    conn.close()
