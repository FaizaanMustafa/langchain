import sqlite3
import sys
import os

conn=sqlite3.connect("SalesDB/sales.db")

cursor= conn.cursor()


cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders(
        id integer primary key AUTOINCREMENT,
        customer_name text not null,
        product_name text not null,
        quanitity  integer not null,
        price real not null,
        total real not null)
        """)
    



cursor.execute("insert into orders (customer_name, product_name, quanitity, price, total) values('Jane Smith','Laptop',1,1000.00,1000.00),('John Doe','Smartphone',2,500.00,500.00)")

conn.commit()
conn.close()