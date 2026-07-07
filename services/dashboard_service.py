from database.database import get_connection
from datetime import date


def get_todays_sales():

    conn = get_connection()
    cursor = conn.cursor()

    today = date.today().strftime("%Y-%m-%d")

    cursor.execute("""
        SELECT SUM(total)
        FROM sales
        WHERE sale_date LIKE ?
    """, (f"{today}%",))

    total = cursor.fetchall()[0]

    conn.close()

    return total if total else 0


def get_transaction_count():

    conn = get_connection()
    cursor = conn.cursor()

    today = date.today().strftime("%Y-%m-%d")

    cursor.execute("""
        SELECT COUNT(*)
        FROM sales
        WHERE sale_date LIKE ?
    """, (f"{today}%",))

    total = cursor.fetchall()[0]

    conn.close()

    return total


def get_employee_count():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT (*)
        FROM employees
    """)

    total = cursor.fetchall()[0]

    conn.close()

    return total


def get_product_count():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM products
    """)

    total = cursor.fetchall()[0]

    conn.close()

    return total


def get_low_stock_count():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT (*)
        FROM products
        WHERE quantity <= reorder_level
    """)

    total = cursor.fetchall()[0]

    conn.close()

    return total


def get_inventory_value():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            SUM(quantity * cost)
        FROM products
    """)

    total = cursor.fetchall()[0]

    conn.close()

    return total if total else 0


def display_dashboard():

    print("\n")
    print("=" * 46)
    print("     RETAIL OPERATIONS DASHBOARD")
    print("=" * 46)

    print(f"Today's Sales:          ${get_todays_sales():,.2f}")
    print(f"Transactions Today:     {get_transaction_count()}")

    print()

    print(f"Employees:              {get_employee_count()}")

    print()

    print(f"Products:               {get_product_count()}")
    print(f"Low Stock Items:        {get_low_stock_count()}")
    print(f"Inventory Value:        ${get_inventory_value():,.2f}")

    print("=" * 46)