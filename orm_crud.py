"""
Implement employee CRUD operations using SQLAlchemy ORM.
Database sessions are obtained from models.py.
"""

from models import Employee, SessionLocal
from datetime import datetime
from db import display_employees


# Add a new employee using SQLAlchemy ORM.
def orm_add_employee():
    session = None

    try:
        session = SessionLocal()

        name = input("Enter employee name: ")
        department = input("Enter department: ")
        salary = float(input("Enter monthly salary: "))
        join_date = datetime.strptime(
            input("Enter joining date (YYYY-MM-DD): "),
            "%Y-%m-%d"
        ).date()

        employee = Employee(
            name=name,
            department=department,
            salary=salary,
            join_date=join_date
        )

        session.add(employee)
        session.commit()

        print("Employee added successfully!")

    except Exception as error:
        if session:
            session.rollback()
        print(f"Error adding employee: {error}")

    finally:
        if session:
            session.close()

# Fetch and display all employee records using SQLAlchemy ORM.
def orm_view_employees():
    session = None

    try:
        session = SessionLocal()

        employees = session.query(Employee).all()

        if not employees:
            print("No employee records found.")
            return

        display_employees(employees)

    except Exception as error:
        print(f"Error retrieving employees: {error}")

    finally:
        if session:
            session.close()

# Search employees by ID or department using SQLAlchemy ORM.
def orm_search_employee():
    session = None

    try:
        session = SessionLocal()

        print("\n1. Search by Employee ID")
        print("2. Search by Department")

        choice = input("Enter your choice: ")

        if choice == "1":
            emp_id = int(input("Enter employee ID: "))

            employees = session.query(Employee).filter(
                Employee.id == emp_id
            ).all()

        elif choice == "2":
            department = input("Enter department: ")

            employees = session.query(Employee).filter(
                Employee.department == department
            ).all()

        else:
            print("Invalid choice.")
            return

        if not employees:
            print("No matching employee records found.")
            return

        display_employees(employees)

    except ValueError:
        print("Employee ID must be a valid integer.")

    except Exception as error:
        print(f"Error searching employees: {error}")

    finally:
        if session:
            session.close()

# Update the salary of an existing employee using SQLAlchemy ORM.
def orm_update_salary():
    session = None

    try:
        session = SessionLocal()

        emp_id = int(input("Enter employee ID: "))
        new_salary = float(input("Enter new salary: "))

        employee = session.query(Employee).filter(
            Employee.id == emp_id
        ).first()

        if employee is None:
            print("Employee not found.")
            return

        employee.salary = new_salary

        session.commit()

        print("Employee salary updated successfully!")

    except ValueError:
        print("Invalid input. Enter valid numeric values.")

    except Exception as error:
        if session:
            session.rollback()
        print(f"Error updating salary: {error}")

    finally:
        if session:
            session.close()

# Delete an employee using SQLAlchemy ORM.
def orm_delete_employee():
    session = None

    try:
        session = SessionLocal()

        emp_id = int(input("Enter employee ID to delete: "))

        employee = session.query(Employee).filter(
            Employee.id == emp_id
        ).first()

        if employee is None:
            print("Employee not found.")
            return

        session.delete(employee)
        session.commit()

        print("Employee deleted successfully!")

    except ValueError:
        print("Employee ID must be a valid integer.")

    except Exception as error:
        if session:
            session.rollback()
        print(f"Error deleting employee: {error}")

    finally:
        if session:
            session.close()
