# ==========================================================
# File: app/utils/error_handler.py
# Purpose:
# Global API error responses
# ==========================================================



def bad_request(error):

    return {

        "error":
        "Bad Request",

        "message":
        str(error)

    },400






def not_found(error):

    return {

        "error":
        "Resource Not Found",

        "message":
        str(error)

    },404






def internal_error(error):

    return {

        "error":
        "Internal Server Error",

        "message":
        str(error)

    },500