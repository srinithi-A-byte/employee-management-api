# ==========================================================
# File: app/services/employee_service.py
# Purpose:
# Employee Business Logic (Refactored)
# ==========================================================

from sqlalchemy.exc import SQLAlchemyError

from app.models.employee import Employee

from app.utils.logger import setup_logger

from app.utils.constants import (
    DEFAULT_DEPARTMENT,
    EMAIL_ALREADY_EXISTS
)

logger = setup_logger()


# ==========================================================
# Create Employee
# ==========================================================

def create_employee(db, data):

    try:

        existing_employee = (
            db.query(Employee)
            .filter(
                Employee.email == data["email"]
            )
            .first()
        )

        if existing_employee:

            raise ValueError(
                EMAIL_ALREADY_EXISTS
            )

        employee = Employee(

            name=data["name"],

            email=data["email"],

            phone=data.get("phone"),

            salary=data["salary"],

            department=data.get(
                "department",
                DEFAULT_DEPARTMENT
            )

        )

        db.add(employee)

        db.flush()

        db.refresh(employee)

        logger.info(
            f"Employee Created : {employee.id}"
        )

        return employee

    except SQLAlchemyError as e:

        logger.error(
            str(e)
        )

        raise


# ==========================================================
# Get Employees
# ==========================================================

def get_employees(

        db,

        page=1,

        limit=10,

        search=None,

        department=None,

        sort="id"

):

    query = db.query(
        Employee
    )


    if search:

        query = query.filter(

            Employee.name.like(
                f"%{search}%"
            )

        )


    if department:

        query = query.filter(

            Employee.department ==
            department

        )


    if sort == "salary":

        query = query.order_by(
            Employee.salary.desc()
        )

    elif sort == "name":

        query = query.order_by(
            Employee.name.asc()
        )

    else:

        query = query.order_by(
            Employee.id.asc()
        )


    total = query.count()


    employees = (

        query

        .offset(
            (page - 1) * limit
        )

        .limit(limit)

        .all()

    )


    return employees, total


# ==========================================================
# Get Employee By ID
# ==========================================================

def get_employee_by_id(
        db,
        employee_id
):

    return (

        db.query(Employee)

        .filter(
            Employee.id == employee_id
        )

        .first()

    )


# ==========================================================
# Update Employee
# ==========================================================

def update_employee(
        db,
        employee_id,
        data
):

    employee = get_employee_by_id(
        db,
        employee_id
    )


    if not employee:

        return None


    fields = [

        "name",

        "email",

        "phone",

        "salary",

        "department",

        "status"

    ]


    for field in fields:

        if field in data:

            setattr(

                employee,

                field,

                data[field]

            )


    db.flush()

    db.refresh(employee)

    logger.info(
        f"Employee Updated : {employee.id}"
    )

    return employee


# ==========================================================
# Delete Employee
# ==========================================================

def delete_employee(
        db,
        employee_id
):

    employee = get_employee_by_id(
        db,
        employee_id
    )


    if not employee:

        return False


    db.delete(employee)

    logger.info(
        f"Employee Deleted : {employee.id}"
    )

    return True