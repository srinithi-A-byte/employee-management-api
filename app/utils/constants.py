# ==========================================================
# File: app/utils/constants.py
# Purpose:
# Common Constants Used Across Project
# ==========================================================


# ==========================================================
# Employee Status
# ==========================================================

ACTIVE_STATUS = "Active"

INACTIVE_STATUS = "Inactive"


# ==========================================================
# Default Values
# ==========================================================

DEFAULT_DEPARTMENT = "General"

DEFAULT_PAGE = 1

DEFAULT_PAGE_SIZE = 10

MAX_PAGE_SIZE = 100


# ==========================================================
# Sorting
# ==========================================================

DEFAULT_SORT_FIELD = "id"

DEFAULT_SORT_ORDER = "asc"


# ==========================================================
# API Messages
# ==========================================================

EMPLOYEE_CREATED = "Employee created successfully"

EMPLOYEE_UPDATED = "Employee updated successfully"

EMPLOYEE_DELETED = "Employee deleted successfully"

EMPLOYEE_NOT_FOUND = "Employee not found"

EMAIL_ALREADY_EXISTS = "Email already exists"

INVALID_REQUEST = "Invalid request"

INTERNAL_SERVER_ERROR = "Internal Server Error"

LOGIN_SUCCESS = "Login successful"

REGISTER_SUCCESS = "User registered successfully"

INVALID_CREDENTIALS = "Invalid username or password"

UNAUTHORIZED = "Unauthorized Access"


# ==========================================================
# JWT
# ==========================================================

TOKEN_TYPE = "Bearer"


# ==========================================================
# Logging Messages
# ==========================================================

LOG_EMPLOYEE_CREATED = "Employee Created"

LOG_EMPLOYEE_UPDATED = "Employee Updated"

LOG_EMPLOYEE_DELETED = "Employee Deleted"

LOG_DATABASE_ERROR = "Database Error"

LOG_VALIDATION_ERROR = "Validation Error"