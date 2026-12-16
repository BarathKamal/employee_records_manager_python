"""
Run the Employee Records Manager application.
Provides separate menus for cursor-based CRUD and SQLAlchemy ORM CRUD.
"""

from mysql.connector import Error

from db import (
    get_connection,
    add_employee,
    view_employees,
    search_employee,
    update_salary,
    delete_employee
)

from orm_crud import (
    orm_add_employee,
    orm_view_employees,
    orm_search_employee,
    orm_update_salary,
    orm_delete_employee
)

from excel_transfer import import_employees_from_excel

# Display and execute cursor-based CRUD operations.
def cursor_crud_menu(connection):

    while True:
        print("\n===== CURSOR-BASED CRUD MENU =====")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Salary")
        print("5. Delete Employee")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        match choice:
            case "1":
                add_employee(connection)

            case "2":
                view_employees(connection)

            case "3":
                search_employee(connection)

            case "4":
                update_salary(connection)

            case "5":
                delete_employee(connection)

            case "6":
                break

            case _:
                print("Invalid choice. Please try again.")


# Display and execute SQLAlchemy ORM CRUD operations.
def orm_crud_menu():

    while True:
        print("\n===== SQLALCHEMY ORM CRUD MENU =====")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Salary")
        print("5. Delete Employee")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        match choice:
            case "1":
                orm_add_employee()

            case "2":
                orm_view_employees()

            case "3":
                orm_search_employee()

            case "4":
                orm_update_salary()

            case "5":
                orm_delete_employee()

            case "6":
                break

            case _:
                print("Invalid choice. Please try again.")


# Run the main application menu and manage the database connection.
def main():

    connection = None

    try:
        connection = get_connection()

        print("Database connection established successfully!")

        while True:
            print("\n===== EMPLOYEE RECORDS MANAGER =====")
            print("1. CRUD using MySQL Cursor")
            print("2. CRUD using SQLAlchemy ORM")
            print("3. Import Employees from Excel")
            print("4. Exit")

            choice = input("Enter your choice: ")

            match choice:
                case "1":
                    cursor_crud_menu(connection)

                case "2":
                    orm_crud_menu()

                case "3":
                    import_employees_from_excel()

                case "4":
                    print("Exiting Employee Records Manager.")
                    break

                case _:
                    print("Invalid choice. Please try again.")

    except Error as error:
        print(f"Database error: {error}")

    finally:
        if connection and connection.is_connected():
            connection.close()
            print("Database connection closed.")


if __name__ == "__main__":
    main()
