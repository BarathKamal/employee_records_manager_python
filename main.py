"""
Run the employee records manager application.
This module checks the database connection when executed directly.
"""

from db import get_connection
from mysql.connector import Error

# Connect to the database and report whether the connection succeeds.
def main():
    try:
        connect = get_connection()
        if (connect):
            print("DB Connection is established successfully")
        connect.close()
    except Error:
        print("Error acquired!")

if __name__ == "__main__":
    main()
