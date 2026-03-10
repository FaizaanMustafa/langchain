import os
import sqlite3

conn=sqlite3.connect("SalesDB/sales.db")

cursor= conn.cursor()


cursor.execute("""
        select * from orders
        """)
rows = cursor.fetchall()
for rows in rows:
    print(rows)

conn.close()