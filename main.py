from services.dashboard_service import display_dashboard

from services.auth_service import login

from services.employee_service import (
    add_employee,
    view_employees,
    search_employee,
    edit_employee,
    delete_employee
)


from services.inventory_service import (
    add_product,
    view_inventory,
    search_product,
    recieve_inventory,
    sell_product,
    low_stock_report,
    inventory_value_report
)

from services.sales_service import (
    start_sale,
    view_sales,
    daily_sales_report,
    top_selling_products
)

from services.report_service import (
    daily_sales_report,
    monthly_sales,
    inventory_by_category,
    most_profitable_products,
    export_inventory
)



def main():

    role = login()

    if role is None:
        return
    
    display_dashboard()
    
    while True:
        print("\n=====================================")
        print("RETAIL OPERATIONS MANAGEMENT SYSTEM ")
        print("=====================================")
        print("1. Employee Management")
        print("2. Inventory Management")
        print("3. Sales")
        print("4. Reports")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":

            if role not in ("Admin", "Manager"):
                print("\nAccess Denied!")
                continue
            
            while True:

                from utils.menu import print_header

                print_header("\nEmployee Management")
                print("1. Add Employee")
                print("2. View Employees")
                print("3. Search Employee")
                print("4. Edit Employee")
                print("5. Delete Employee")
                print("6. Return")

                employee_choice = input ("Choose an option: ")

                if employee_choice == "1":
                    add_employee()

                elif employee_choice == "2":
                    view_employees()

                elif employee_choice == "3":
                    search_employee()

                elif employee_choice == "4":
                    edit_employee()

                elif employee_choice == "5":
                    delete_employee()

                elif employee_choice == "6":
                    break
            else:
                print("Invalid option.")

        elif choice == "2":
           
            while True:

                from utils.menu import print_header

                print_header("\nInventory Management")
                print("1. Add Product")
                print("2. View Inventory")
                print("3. Search Product")
                print("4. Receive Inventory")
                print("5. Sell Product")
                print("6. Low Stock Report")
                print("7. Inventory Value Report")
                print("8. Return")

                inventory_choice = input("Choose an option: ")

                if inventory_choice == "1":
                    add_product()

                elif inventory_choice == "2":
                    view_inventory()

                elif inventory_choice == "3":
                    search_product()

                elif inventory_choice == "4":
                    recieve_inventory()

                elif inventory_choice == "5":
                    sell_product()

                elif inventory_choice == "6":
                    low_stock_report()

                elif inventory_choice == "7":
                    inventory_value_report()

                elif inventory_choice == "8":
                    break
            else:
                print("Invalid option.")
        elif choice == "3":

            if role not in ("Admin", "Manager", "Cashier"):
                print("\nAccess Denied!")
                continue

            while True:

                from utils.menu import print_header

                print_header("\nSales")
                print("1. Start Sale")
                print("2. Sales History")
                print("3. Today's Sales")
                print("4. Top Selling Products")
                print("5. Return")

                sales_choice = input("Choose: ")

                if sales_choice == "1":
                    start_sale()

                elif sales_choice == "2":
                    view_sales()

                elif sales_choice == "3":
                    daily_sales_report()
                
                elif sales_choice == "4":
                    top_selling_products()

                elif sales_choice == "5":
                    break

                else:
                    print("Invalid option.")


        elif choice == "4":
            
            while True:

                print("\nReports")
                print("1. Daily Sales")
                print("2. Monthly Sales")
                print("3. Inventory by Category")
                print("4. Most Profitable Products")
                print("5. Export Inventory to CSV")
                print("6. Return")

                report_choice = input("Choose: ")

                if report_choice == "1":
                    daily_sales_report()

                elif report_choice == "2":
                    monthly_sales()

                elif report_choice == "3":
                    inventory_by_category()

                elif report_choice == "4":
                    most_profitable_products()

                elif report_choice == "5":
                    export_inventory()

                elif report_choice == "6":
                    break

                else:
                    print("Invalid option.")

        elif choice == "5":
            print("\nLogging out...")
            break

        else:
            print("\nInvalid option. Please try again.")

if __name__ == "__main__":
    main()
    