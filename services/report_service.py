from database.database import get_connection
import csv
from datetime import date


def daily_sales_report():
    
    conn = get_connection()
    cursor = conn.cursor()

    today = date.today().strftime("%Y-%m-%d")

    cursor.execute("""
        SELECT
            sale_id,
            sale_date,
            total
        FROM sales
        WHERE sale_date LIKE ?
        ORDER BY sale_date
        """,
        (f"{today}%"))
    
    sales = cursor.fetchall()

    conn.close()

    print("\nToday's Sales\n")

    total = 0

    for sale in sales:

        print(
            f"Sale #{sale[0]}"
            f"   ${sale[2]:.2f}"
        )

        total += sale[2]
    print("--------------------")
    print(f"Total Sales: ${total:.2f}")


def monthly_sales():

    conn = get_connection()
    cursor = conn.cursor()

    month = input("Enter Month (YYYY-MM)")

    cursor.execute("""
        SELECT
            COUNT(*),
            SUM(total)
        FROM sales
        WHERE sale_date LIKE ?
    """,
        
    (f"{month}%",))

    result = cursor.fetchall()

    conn.close()

    print("\nMonthly Report")
    print(f"Transactions: {result[0]}")
    print(f"Revenue: ${result[1] or 0:.2f}")


def inventory_by_category():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        category,
        COUNT(*),
        SUM(quantity),
    FROM products
    GROUP BY category
    ORDER BY category
    """)
    
    results = cursor.fetchall()

    conn.close()

    print("\nInventory by Category\n")

    for row in results:

        print(

            f"{row[0]}"
            f" | Products: {row[1]}"
            f" | Units: {row[2]}"
            f" | Value: ${row[3]:.2f}"
        )


def most_profitable_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        product_name,
        cost,
        price,
        (price-cost) AS profit
    FROM products
    ORDER BY profit DESC
    """)

    products = cursor.fetchall()

    conn.close()

    print("\nProfit Per Item\n")

    for product in products:

        print(
            f"{product[0]}"
            f" Profit: ${product[3]:.2f}"
        )


def export_inventory():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM products
    """)

    products = cursor.fetchall()

    conn.close()

    with open(

        "reports/inventory_report.csv",
        "w",

        newline=""
    
    ) as file:
        
        writer = csv.writer(file)

        writer.writerow([
            "ID",
            "Product",
            "Category",
            "Supplier",
            "Quantity",
            "Cost",
            "Price",
            "Rorder"
        ])

        writer.writerows(products)

    print("\nInventory exported successfully!")


