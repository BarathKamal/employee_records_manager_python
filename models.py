"""Define the SQLAlchemy employee model and database setup.
Database connection parameters are loaded from the project configuration.
"""

from sqlalchemy import create_engine, Column, Integer, String, Numeric, Date
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.engine import URL
from config import DB_CONFIG

DB_URL = URL.create(
    drivername = "mysql+pymysql",
    username = DB_CONFIG["user"],
    password = DB_CONFIG["password"],
    host = DB_CONFIG["host"],
    database = DB_CONFIG["database"]
)

# Creating a Database Engine
engine = create_engine(DB_URL)

# Creating a Base class
Base = declarative_base()

# Employee model class inheriting Base class for Class-Table management by SQLAlchemy
class Employee(Base):

    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    department = Column(String(50))
    salary = Column(Numeric(10, 2))
    join_date = Column(Date)

# Creating a sessionmaker object
SessionLocal = sessionmaker(bind = engine)

# Creates all the model classes automatically
Base.metadata.create_all(engine)

if (__name__ == "__main__"):
    # Creating a session instance
    session = SessionLocal()

    print("SQLAlchemy engine and session created successfully")

