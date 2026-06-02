import sqlite3

conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO products (name, size, color, price, stock)
VALUES (?, ?, ?, ?, ?)
""", (
    "Floral Kurti",
    "XL",
    "Black",
    1499,
    12
))

conn.commit()
conn.close()

print("Product Added Successfully")