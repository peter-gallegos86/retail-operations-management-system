from database.database import get_connection
from datetime import datetime
from datetime import date

def display_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        product_id,
        product_name,
        quantity,
        price
    FROM products
    ORDER BY product_name
    """)

    products = cursor.fetchall()

    conn.close()

    print("\nAvailable Products\n")

    for product in products:

        print(
            f"{product[0]} | "
            f"{product[1]} | "
            f"Stock: {product[2]} | "
            f"${product[3]:.2f}"
        )


def start_sale():

    conn = get_connection()
    cursor = conn.cursor()

    cart = []
    total = 0

    while True:

        display_products()
        product_id = input("\nProduct ID (0 to finish): ")
        
        if product_id == "0":
            break

        quantity = int (input("Quantity: "))

        cursor.execute("""
        SELECT
            product_name,
            quantity,
            price
        FROM products
        WHERE product_id=?
        """, (product_id,))

        product = cursor.fetchone()

        if product is None:

            print("Product not found.")
            continue

        name = product[0]
        stock = product[1]
        price = product[2]

        if quantity > stock:

            print("Not enough stock available.")
            continue

        subtotal = quantity * price
        total += subtotal

        cart.append(
            (
                product_id,
                quantity,
                price,
                subtotal,
                name
            )
        )

    print("\nShopping Cart\n")

    for item in cart:

        print(
            f"{item[4]}  "
            f"x{item[1]}  "
            f"${item[3]:.2f}"
        )

    print(f"\nTOTAL: ${total:.2f}")


    sale_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
    INSERT INTO sales
    (
    sale_date,
    total
    )
    VALUES (?,?)
    """,
    (
    sale_date,
    total
    ))

    sale_id = cursor.lastrowid


    for item in cart:

        cursor.execute("""
        INSERT INTO sale_items
        (
            sale_id,
            product_id,
            quantity,
            price
        )
                       
        VALUES (?,?,?,?)
        """,

        (
            sale_id,
            item[0],
            item[1],
            item[2]
        ))

        cursor.execute("""
        UPDATE products
        SET quantity = quantity - ?
        WHERE product_id = ?
        """,
        (
            item[1],
            item[0]
        ))


    conn.commit()

    conn.close()

    print_receipt(
        sale_id,
        sale_date,
        cart,
        total
    )


def print_receipt(sale_id, sale_date, cart, total):

    print("\n")
    print("=" * 40)
    print("     Retail OPERATIONS SYSTEM")
    print("=" * 40)

    print(f"Sale ID: {sale_id}")
    print(f"Date : {sale_date}")

    print("-" * 40)

    for item in cart:

        print(
            f"{item[4]:20}"
            f"{item[1]:>3} x "
            f"${item[2]:>6.2f}"
        )

    print("-" * 40)
    print(f"TOTAL: ${total:.2f}")
    print("=" * 40)
    print("Thank you for shopping with us!")
    print("=" * 40)


def view_sales():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM sales
        ORDER BY sale_date DESC
    """)

    sales = cursor.fetchall()

    conn.close()

    print("\nSales HISTORY\n")

    for sale in sales:

        print(
            f"""
Sale ID : {sale[0]}

Date    : {sale[1]}

Total   : ${sale[2]:.2f}

-------------------------
"""
        )


def daily_sales_report():

    today = date.today().strftime("%Y-%m-%d")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            SUM(total)
        FROM sales
        WHERE sale_date LIKE ?
    """, (f"{today}%",))

    result = cursor.fetchall()

    conn.close()

    sales_count = result[0]
    total_sales = result[1]

    if total_sales is None:
        total_sales = 0

    print("\nToday's Sales\n")
    print(f"Transactions : {sales_count}")
    print(f"Revenue      : ${total_sales:.2f}")


def top_selling_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
                   
            products.product_name,
            SUM(sale_items.quantity)
                   
        FROM sale_items
        JOIN products
                   
        ON sale_items.product_id =
        products.product_id
                   
        GROUP BY products.product_name
        ORDER BY SUM(sale_items.quantity)
        DESC
    """)

    results = cursor.fetchall()

    conn.close()

    print("\nTop Selling Products\n")

    for product in results:

        print(
            f"{product[0]} : {product[1]}"
        )