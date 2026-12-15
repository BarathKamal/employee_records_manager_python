"""
Run the employee records manager's interactive CRUD menu.
This module opens a database connection when executed directly.
"""

from db import (
    get_connection,
    add_employee,
    view_employees,
    search_employee,
    update_salary,
    delete_employee)
from mysql.connector import Error

# Run the employee CRUD menu and close the database connection on exit.
def main():
    try:
        connection = get_connection()

        while True:
            print("\n===== EMPLOYEE CRUD MENU =====")
            print("1. Add Employee")
            print("2. View Employees")
            print("3. Search Employee")
            print("4. Update Salary")
            print("5. Delete Employee")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                add_employee(connection)
            elif choice == "2":
                view_employees(connection)
            elif choice == "3":
                search_employee(connection)
            elif choice == "4":
                update_salary(connection)
            elif choice == "5":
                delete_employee(connection)
            elif choice == "6":
                print("Exiting application.")
                break
            else:
                print("Invalid choice.")

    except Error as e:

        print(f"Database error: {e}")

    finally:
        if connection:
            connection.close() 

if __name__ == "__main__":
    main()

