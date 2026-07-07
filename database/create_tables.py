from database import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    department TEXT,
    position TEXT,
    hourly_rate REAL,
    hire_date TEXT
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    supplier TEXT,
    quantity INTEGER DEFAULT 0,
    cost REAL NOT NULL,
    price REAL NOT NULL,
    reorder_level INTEGER DEFAULT 10
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sale_date TEXT,
    total REAL
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS sale_items (
    sale_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sale_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    price REAL,
               
    FOREIGN KEY(sale_id)
        REFERENCES sales(sale_id),
    FOREIGN KEY(product_id)
        REFERENCES products(product_id)
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
               
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL
)
""")

conn.commit()
conn.close()

print("Database created successfully!")


