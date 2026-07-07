from database.database import get_connection
from models.employee import Employee

def add_employee():
    print("\n=== Add Employee ===")

    first_name = input("First Name: ")
    last_name = input("Last Name: ")
    department = input("Department: ")
    position = input("Position: ")
    hourly_rate = float(input("Hourly Rate: "))
    hire_date = input("Hire Date (YYYY-MM-DD): ")

    employee = Employee(
        first_name,
        last_name,
        department,
        position,
        hourly_rate,
        hire_date,
    )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO employees
        (
            first_name,
            last_name,
            department,
            position,
            hourly_rate,
            hire_date
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            employee.first_name,
            employee.last_name,
            employee.department,
            employee.position,
            employee.hourly_rate,
            employee.hire_date,
        ),
    )

    conn.commit()
    conn.close()

    print("\nEmployee added successfully!")

def view_employees():

    conn = get_connection()
    cursor = conn.cursor()

    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM employees
    ORDER BY last_name
    """)

    employees = cursor.fetchall()

    conn.close()

    print("\n===== Employees =====\n")

    for employee in employees:

            print(f"""
Employee ID : {employee[0]}
Name        : {employee[1]} {employee[2]}
Department  : {employee[3]}
Position    : {employee[4]}
Hourly Rate : ${employee[5]:.2f}
Hire Date   : {employee[6]}
-------------------------------------
""")
            

def search_employee():

    conn = get_connection()
    cursor = conn.cursor()

    search = input("\nEnter first or last name: ")

    cursor.execute("""
        SELECT *
        FROM employees
        WHERE first_name LIKE ?
        OR last_name LIKE ?
    """, (f"%{search}%", f"%{search}%"))
    
    employees = cursor.fetchall()

    conn.close()

    if not employees:
         print("\nNo employees found.")
         return
    print("\nSearch Results\n")

    for employee in employees:
         
         print(f"""
Employee ID : {employee[0]}
Name        : {employee[1]} {employee[2]}
Department  : {employee[3]}
Position    : {employee[4]}
Hourly Rate : ${employee[5]:.2f}
Hire Date   : {employee[6]}
-------------------------------------
""")
         

def edit_employee():
     
    conn = get_connection()
    cursor = conn.cursor()

    employee_id = input("Employee ID to edit: ")

    cursor.execute("""
        SELECT *
        FROM employees
        WHERE employee_id = ?
    """, (employee_id,))
     
    employee = cursor.fetchone()

    if employee is None:
        print("\nEmployee not found.")
        conn.close()
        return
     
    print("\nLeave blank to keep current value. \n")

    from utils.validation import(
        get_int,
        get_float,
        get_non_empty
    )

    first_name = get_non_empty(f"First Name ({employee[1]}): ") or employee [1]
    last_name = get_non_empty(f"Last Name ({employee[2]}): ") or employee[2]
    department = get_non_empty(f"Department ({employee[3]}): ") or employee[3]
    position = get_non_empty(f"Position ({employee[4]}): ") or employee[4]

    rate = get_float(f"Hourly Rate ({employee[5]}): ")

    if rate == "":
        rate = employee[5]
    else:
        rate = float(rate)

    hire_date = get_int(f"Hire Date ({employee[6]}): ") or employee [6]

    cursor.execute("""
        UPDATE employees
        SET
            first-name=?,
            last_name=?,
            department=?,
            position=?,
            hourly_rate=?,
            hire_date=?
        WHERE employee_id=?
    """, (
        first_name,
        last_name,
        department,
        position,
        rate,
        hire_date,
        employee_id
    ))

    conn.commit()
    conn.close()

    print("\nEmployee updated!")


def delete_employee():
     
    conn = get_connection()
    cursor = conn.cursor()

    employee_id = input("Employee ID to delete: ")

    cursor.execute("""
        SELECT first_name, last_name
        FROM employees
        WHERE employee_id=?
    """, (employee_id,))

    employee = cursor.fetchone()

    if employee is None:
        print("\nEmployee not found.")
        conn.close()
        return
    
    confirm = input (
        f"Delet {employee[0]} {employee[1]}? (y/n): "
    )

    if confirm.lower() == "y":
        
        cursor.execute("""
            DELETE FROM employees
            WHERE employee_id=?
        """, (employee_id,))

        conn.commit()

        print("\nEmployee deleted.")
    
    else:

        print("\nDelete concelled.")

    conn.close()

        

