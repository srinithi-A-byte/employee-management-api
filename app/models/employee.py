# ==========================================================
# File: app/models/employee.py
# Purpose:
# Employee database table model
# ==========================================================


from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime
)


from datetime import datetime


from app.database.session import Base





# ==========================================================
# Employee Model
#
# Python Class
#        |
#        ↓
# SQLAlchemy ORM
#        |
#        ↓
# employees Table
#
# ==========================================================


class Employee(Base):


    # Database table name

    __tablename__ = "employees"




    # ------------------------------------------------------
    # Primary Key
    #
    # Every employee has unique id
    # ------------------------------------------------------

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )




    # ------------------------------------------------------
    # Employee Name
    # ------------------------------------------------------

    name = Column(
        String(100),
        nullable=False
    )




    # ------------------------------------------------------
    # Email
    #
    # unique=True:
    # Same email cannot repeat
    # ------------------------------------------------------

    email = Column(
        String(100),
        unique=True,
        nullable=False
    )




    # ------------------------------------------------------
    # Phone Number
    # ------------------------------------------------------

    phone = Column(
        String(15)
    )




    # ------------------------------------------------------
    # Salary
    # ------------------------------------------------------

    salary = Column(
        Integer,
        nullable=False
    )




    # ------------------------------------------------------
    # Department
    #
    # Example:
    # IT
    # HR
    # Finance
    # ------------------------------------------------------

    department = Column(
        String(100)
    )




    # ------------------------------------------------------
    # Employee Status
    # ------------------------------------------------------

    status = Column(
        String(20),
        default="Active"
    )




    # ------------------------------------------------------
    # Created Time
    # ------------------------------------------------------

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )




    # ------------------------------------------------------
    # Updated Time
    # ------------------------------------------------------

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )




    # Debug representation

    def __repr__(self):

        return f"<Employee {self.name}>"