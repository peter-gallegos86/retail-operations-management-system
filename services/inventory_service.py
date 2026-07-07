from utils.table_formatter import print_table
from database.database import get_connection
from models.product import Product


def add_product():

    print("\n=== Add Product ===")

    name = get_non_empty("Product Name: ")
    category = get_non_empty("Category: ")
    supplier = get_non_empty("Supplier: ")

    from utils.validation import (
        get_int,
        get_float,
        get_non_empty
    )

    quantity = get_int("Quantity: ")
    cost = get_float(input("Cost: "))
    price = get_float(input("Selling Price: "))
    reorder = get_int(input("Reorder Level: "))

    product = Product(
        name,
        category,
        supplier,
        quantity,
        cost,
        price,
        reorder
    )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO products
    (
        product_name,
        category,
        supplier,
        quantity,
        cost,
        price,
        reorder_level
    )
    
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    
    (
        product.product_name,
        product.category,
        product.supplier,
        product.quantity,
        product.cost,
        product.price,
        product.reorder_level
    ))

    conn.commit()
    conn.close()

    print("\nProduct Added!")


def view_inventory():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            product_id,
            product_name,
            category,
            quantity,
            cost,
            price,
            reorder_level
        FROM products
        ORDER BY category, product_name
    """)

    products = cursor.fetchall()

    conn.close()

    table = []

    for product in products:
        
       status = "LOW" if product[3] <= product[6] else "OK"

       table.append([
           product[0],
           product[1],
           product[2],
           product[3],
           f"${product[4]:.2f}",
           f"${product[5]:.2f}",
           status
       ])

    headers = [
        "ID",
        "Product",
        "Category",
        "Quantity",
        "Cost",
        "Price",
        "Status"
    ]

    print_table(table, headers)
        

def search_product():

    conn = get_connection()
    cursor = conn.cursor()

    search = input("\nEnter product name or category: ")

    cursor.execute("""
        SELECT *
        FROM products
        WHERE product_name LIKE ?
        OR category LIKE ?
        ORDER BY product_name
    """, (f"%{search}%", f"%{search}%"))
    
    products = cursor.fetchall()

    conn.close()

    if not products:
        print("\nNo matching products found.")
        return
    print("\nSearch Results:\n")

    for product in products:

        print(f"""
ID: {product[0]}
Product: {product[1]}
Category: {product[2]}
Supplier: {product[3]}
Quantity: {product[4]}
Cost: ${product[5]:.2f}
Price: ${product[6]:.2f}
Reorder Level: {product[7]}
-------------------------
""")
        

def recieve_inventory():

    conn = get_connection()
    cursor = conn.cursor()

    product_id  = input("Product ID: ")

    amount = int(input("Quantity Received: "))

    cursor.execute("""
        UPDATE products
        SET quantity = quantity + ?
        WHERE product_id = ?
    """, (amount, product_id))

    conn.commit()

    print("\nInventory Updated!")

    conn.close()


def sell_product():

    conn = get_connection()
    cursor = conn.cursor()

    product_id = input("Product ID: ")

    quantity_sold = int(input("Quantity Sold: "))

    cursor.execute("""
        SELECT quantity
        FROM products
        WHERE product_id=?
    """, (product_id,))

    result = cursor.fetchone()

    if result is None:

        print("Product not found.")

        conn.close()

        return
    cursor.execute("""
        UPDATE products
        SET quantity = quantity - ?
        WHERE product_id = ?
    """, (quantity_sold, product_id))

    conn.commit()
    conn.close()

    print("\nSale completed!")


def low_stock_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM products
        WHERE quantity <= reorder_level
        ORDER BY quantity
    """)

    products = cursor.fetchall()

    conn.close()

    print("\nLOW STOCK REPORT\n")

    if not products:

        print("Everything is fully stocked!")

        return
    for product in products:

        print(f"""
{product[1]}

Quantity: {product[4]}

Reorder Level: {product[7]}
-------------------------
""")
        

def inventory_value_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            product_name,
            quantity,
            cost
        FROM products
    """)

    products = cursor.fetchall()

    conn.close()

    total_value = 0

    print("\nINVENTORY VALUE\n")

    for product in products:

        value = product[1] * product[2]

        total_value += value

        print(f"{product[0]}: ${value:.2f}")

    print("-------------------------")
    print(f"Total Inventory Value: ${total_value:.2f}")