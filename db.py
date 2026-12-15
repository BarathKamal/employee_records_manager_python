"""Provide database connection and employee CRUD helpers (Cursor-based).
Database settings come from the project's configuration module.
"""

import mysql.connector
from config import DB_CONFIG

# Open and return a database connection using the configured settings.
def get_connection():
    connection = mysql.connector.connect(**DB_CONFIG)
    
    return connection

# Print employee records using the database result column order.
def display_employees(employees):

    print("\n========== EMPLOYEE RECORDS ==========")

    for employee in employees:

        if hasattr(employee,"id"):
            emp_id = employee.id
            name = employee.name
            department = employee.department
            salary = employee.salary
            join_date = employee.join_date
        else:
            emp_id, name, department, salary, join_date = employee

        print(f"""
        Employee ID : {emp_id}
        Name        : {name}
        Department  : {department}
        Salary      : {salary}
        Joining Date: {join_date}
        --------------------------------
        """)

# Collect employee details and insert the new record into the database.
def add_employee(connection):

    try:
        cursor = connection.cursor()

        name = input("Enter employee name: ")
        department = input("Enter department: ")
        salary = float(input("Enter monthly salary: "))
        join_date = input("Enter joining date (YYYY-MM-DD): ")

        query = """
            INSERT INTO employees (name, department, salary, join_date)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(query, (name, department, salary, join_date))
        connection.commit()

        print("Employee added successfully!")

    except mysql.connector.Error as error:
        if connection:
            connection.rollback()
        print(f"Database error: {error}")

    except ValueError:
        print("Invalid salary. Please enter a numeric value.")

    finally:
        if cursor:
            cursor.close()

# Fetch and display every employee record in the database.
def view_employees(connection):

    try:
        cursor = connection.cursor()

        query = "SELECT * FROM employees"
        cursor.execute(query)

        employees = cursor.fetchall()

        if not employees:
            print("No employee records found.")
            return

        display_employees(employees)

    except mysql.connector.Error as error:
        print(f"Database error: {error}")

    finally:
        if cursor:
            cursor.close()

# Fetch and display employees matching an ID or department selection.
def search_employee(connection):
    try:
        cursor = connection.cursor()

        print("\n1. Search by Employee ID")
        print("2. Search by Department")

        choice = input("Enter your choice: ")

        if choice == "1":
            emp_id = int(input("Enter employee ID: "))

            query = "SELECT * FROM employees WHERE id = %s"
            cursor.execute(query, (emp_id,))

        elif choice == "2":
            department = input("Enter department: ")

            query = "SELECT * FROM employees WHERE department = %s"
            cursor.execute(query, (department,))

        else:
            print("Invalid choice.")
            return

        employees = cursor.fetchall()

        if not employees:
            print("No matching employee records found.")
            return

        display_employees(employees)

    except mysql.connector.Error as error:
        print(f"Database error: {error}")

    except ValueError:
        print("Employee ID must be a valid integer.")

    finally:
        if cursor:
            cursor.close()

# Update and commit the salary when the selected employee exists.
def update_salary(connection):
    try:
        cursor = connection.cursor()

        emp_id = int(input("Enter employee ID: "))
        new_salary = float(input("Enter new salary: "))

        query = """
            UPDATE employees
            SET salary = %s
            WHERE id = %s
        """

        cursor.execute(query, (new_salary, emp_id))

        if cursor.rowcount == 0:
            print("Employee not found.")
        else:
            connection.commit()
            print("Employee salary updated successfully!")

    except mysql.connector.Error as error:
        if connection:
            connection.rollback()
        print(f"Database error: {error}")

    except ValueError:
        print("Invalid input. Enter valid numeric values.")

    finally:
        if cursor:
            cursor.close()

# Delete and commit the employee record selected by ID.
def delete_employee(connection):
    try:
        cursor = connection.cursor()

        emp_id = int(input("Enter employee ID to delete: "))

        query = "DELETE FROM employees WHERE id = %s"

        cursor.execute(query, (emp_id,))

        if cursor.rowcount == 0:
            print("Employee not found.")
        else:
            connection.commit()
            print("Employee deleted successfully!")

    except mysql.connector.Error as error:
        if connection:
            connection.rollback()
        print(f"Database error: {error}")

    except ValueError:
        print("Employee ID must be a valid integer.")

    finally:
        if cursor:
            cursor.close()
