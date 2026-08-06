# ==========================================================
# File: app/schemas/employee_schema.py
# Purpose:
# Validate Employee API input data
# ==========================================================


from email_validator import (
    validate_email,
    EmailNotValidError
)





# ==========================================================
# Employee Validation Function
#
# API request data:
#
# {
#   name,
#   email,
#   salary
# }
#
# Check before database save.
# ==========================================================


def validate_employee(data):


    errors = {}




    # ------------------------------------------------------
    # Name Validation
    #
    # Employee name is required
    # ------------------------------------------------------

    if not data.get("name"):

        errors["name"] = (
            "Name is required"
        )




    # ------------------------------------------------------
    # Email Validation
    # ------------------------------------------------------

    email = data.get("email")


    if not email:

        errors["email"] = (
            "Email is required"
        )


    else:

        try:

            validate_email(
                email
            )


        except EmailNotValidError:

            errors["email"] = (
                "Invalid email format"
            )




    # ------------------------------------------------------
    # Salary Validation
    #
    # Salary should be greater than 0
    # ------------------------------------------------------

    salary = data.get("salary")


    if salary is None:

        errors["salary"] = (
            "Salary is required"
        )


    elif salary <= 0:

        errors["salary"] = (
            "Salary must be positive"
        )




    return errors