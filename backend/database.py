import sqlite3

DATABASE_NAME = "inventory.db"

def get_connection():
    return sqlite3.connect(DATABASE_NAME)

def create_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        size TEXT,
        color TEXT,
        price REAL,
        stock INTEGER
    )
    """)

    conn.commit()
    conn.close()

def add_product(name, size, color, price, stock):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO products
    (name, size, color, price, stock)
    VALUES (?, ?, ?, ?, ?)
    """, (name, size, color, price, stock))

    conn.commit()
    conn.close()

def get_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")

    rows = cursor.fetchall()

    conn.close()

    products = []

    for row in rows:

        products.append({
            "id": row[0],
            "name": row[1],
            "size": row[2],
            "color": row[3],
            "price": row[4],
            "stock": row[5]
        })

    return products
def delete_product(product_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM products WHERE id = ?",
        (product_id,)
    )

    conn.commit()
    conn.close()
def update_product(
    product_id,
    name,
    size,
    color,
    price,
    stock
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE products
        SET
            name=?,
            size=?,
            color=?,
            price=?,
            stock=?
        WHERE id=?
        """,
        (
            name,
            size,
            color,
            price,
            stock,
            product_id
        )
    )

    conn.commit()
    conn.close()