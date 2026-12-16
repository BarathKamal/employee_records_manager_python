"""
Implement Excel file data conversion to SQL data
"""
import pandas as pd
from models import engine

# conversion of excel data into sql data
def import_employees_from_excel():
    df = pd.read_excel("data/employee_input.xlsx")

    df.to_sql(
        "employees",
        engine,
        if_exists="append",
        index=False
    )
