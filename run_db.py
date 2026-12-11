import sqlite3
conn = sqlite3.connect('wiremit.db')
cur = conn.cursor
with open('schema_sqlite.sql', 'r') as f:
    cur.excutescript(f.read())

    conn.commit()
    print("DONE! Database created: wiremit.db")

    cur.execute("SELECT status, COUNT(*) FROM transfers GROUP BY status")
    for row in cur.fetchall():
        print(row)
        conn.close()
        