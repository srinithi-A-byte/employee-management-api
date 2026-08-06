# ==========================================================
# File: app/routes/employee.py
# Purpose:
# Employee REST API Endpoints
# ==========================================================

from flask import (
    Blueprint,
    request
)

from flask_jwt_extended import (
    jwt_required
)

from app.database.session import (
    get_db
)

from app.schemas.employee_schema import (
    validate_employee
)

from app.services.employee_service import (
    create_employee,
    get_employees,
    get_employee_by_id,
    update_employee,
    delete_employee
)

from app.utils.response import (
    success_response,
    error_response,
    pagination_response
)

from app.utils.logger import (
    setup_logger
)

logger = setup_logger()


# ==========================================================
# Employee Blueprint
# ==========================================================

employee_bp = Blueprint(
    "employee",
    __name__
)

# ==========================================================
# CREATE EMPLOYEE
# ==========================================================

@employee_bp.route(
    "/employees",
    methods=["POST"]
)
@jwt_required()
def add_employee():
    """
    Create Employee
    ---
    tags:
      - Employee

    security:
      - Bearer: []

    parameters:
      - in: body
        name: employee
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
              example: Arun

            email:
              type: string
              example: arun@gmail.com

            phone:
              type: string
              example: 9876543210

            salary:
              type: integer
              example: 50000

            department:
              type: string
              example: IT

    responses:
      201:
        description: Employee Created

      400:
        description: Validation Error

      409:
        description: Email Already Exists
    """

    try:

        data = request.get_json()

        errors = validate_employee(data)

        if errors:

            return error_response(
                "Validation Failed",
                400,
                errors
            )

        db = next(get_db())

        employee = create_employee(
            db,
            data
        )

        logger.info(
            f"Employee Created : {employee.id}"
        )

        return success_response(

            "Employee created successfully",

            {
                "employee_id": employee.id
            },

            201

        )

    except ValueError as e:

        logger.warning(str(e))

        return error_response(
            str(e),
            409
        )

    except Exception as e:

        logger.error(str(e))

        return error_response(
            "Internal Server Error",
            500
        )
# ==========================================================
# GET EMPLOYEES
#
# Pagination
# Search
# Filter
# Sorting
# ==========================================================

@employee_bp.route(
    "/employees",
    methods=["GET"]
)
@jwt_required()
def list_employees():
    """
    Get Employees
    ---
    tags:
      - Employee

    security:
      - Bearer: []

    parameters:

      - name: page
        in: query
        type: integer
        default: 1

      - name: limit
        in: query
        type: integer
        default: 10

      - name: search
        in: query
        type: string

      - name: department
        in: query
        type: string

      - name: sort
        in: query
        type: string
        default: id

    responses:

      200:
        description: Employee List Returned Successfully

      500:
        description: Internal Server Error
    """

    try:

        page = int(
            request.args.get(
                "page",
                1
            )
        )

        limit = int(
            request.args.get(
                "limit",
                10
            )
        )

        search = request.args.get(
            "search"
        )

        department = request.args.get(
            "department"
        )

        sort = request.args.get(
            "sort",
            "id"
        )

        db = next(
            get_db()
        )

        employees, total = get_employees(

            db,

            page,

            limit,

            search,

            department,

            sort

        )

        result = []

        for emp in employees:

            result.append({

                "id": emp.id,

                "name": emp.name,

                "email": emp.email,

                "phone": emp.phone,

                "salary": emp.salary,

                "department": emp.department,

                "status": emp.status

            })

        return pagination_response(

            "Employees fetched successfully",

            result,

            page,

            limit,

            total

        )

    except Exception as e:

        logger.error(str(e))

        return error_response(

            "Internal Server Error",

            500

        )


# ==========================================================
# GET EMPLOYEE BY ID
# ==========================================================

@employee_bp.route(
    "/employees/<int:id>",
    methods=["GET"]
)
@jwt_required()
def get_employee(id):
    """
    Get Employee By ID
    ---
    tags:
      - Employee

    security:
      - Bearer: []

    parameters:
      - name: id
        in: path
        required: true
        type: integer

    responses:
      200:
        description: Employee Details

      404:
        description: Employee Not Found
    """

    try:

        db = next(
            get_db()
        )

        employee = get_employee_by_id(
            db,
            id
        )

        if not employee:

            return error_response(
                "Employee not found",
                404
            )

        return success_response(

            "Employee fetched successfully",

            {

                "id": employee.id,

                "name": employee.name,

                "email": employee.email,

                "phone": employee.phone,

                "salary": employee.salary,

                "department": employee.department,

                "status": employee.status

            }

        )

    except Exception as e:

        logger.error(str(e))

        return error_response(
            "Internal Server Error",
            500
        )


# ==========================================================
# UPDATE EMPLOYEE
# ==========================================================

@employee_bp.route(
    "/employees/<int:id>",
    methods=["PUT"]
)
@jwt_required()
def edit_employee(id):
    """
    Update Employee
    ---
    tags:
      - Employee

    security:
      - Bearer: []

    parameters:

      - name: id
        in: path
        required: true
        type: integer

      - in: body
        name: employee
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
            email:
              type: string
            phone:
              type: string
            salary:
              type: integer
            department:
              type: string

    responses:

      200:
        description: Employee Updated

      404:
        description: Employee Not Found
    """

    try:

        data = request.get_json()

        db = next(
            get_db()
        )

        employee = update_employee(
            db,
            id,
            data
        )

        if not employee:

            return error_response(
                "Employee not found",
                404
            )

        logger.info(
            f"Employee Updated : {id}"
        )

        return success_response(

            "Employee updated successfully",

            {

                "employee_id": employee.id

            }

        )

    except Exception as e:

        logger.error(str(e))

        return error_response(
            "Internal Server Error",
            500
        )
# ==========================================================
# DELETE EMPLOYEE
# ==========================================================

@employee_bp.route(
    "/employees/<int:id>",
    methods=["DELETE"]
)
@jwt_required()
def remove_employee(id):
    """
    Delete Employee
    ---
    tags:
      - Employee

    security:
      - Bearer: []

    parameters:

      - name: id
        in: path
        required: true
        type: integer

    responses:

      200:
        description: Employee Deleted Successfully

      404:
        description: Employee Not Found

      500:
        description: Internal Server Error
    """

    try:

        db = next(
            get_db()
        )

        result = delete_employee(
            db,
            id
        )

        if not result:

            return error_response(
                "Employee not found",
                404
            )

        logger.info(
            f"Employee Deleted : {id}"
        )

        return success_response(

            "Employee deleted successfully"

        )

    except Exception as e:

        logger.error(str(e))

        return error_response(

            "Internal Server Error",

            500

        )