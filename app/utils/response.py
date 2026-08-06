# ==========================================================
# File: app/utils/response.py
# Purpose:
# Common API Response Helper
# ==========================================================

from flask import jsonify


# ==========================================================
# Success Response
# ==========================================================

def success_response(
        message,
        data=None,
        status=200
):

    response = {

        "success": True,

        "message": message,

        "data": data

    }

    return jsonify(
        response
    ), status


# ==========================================================
# Error Response
# ==========================================================

def error_response(
        message,
        status=400,
        errors=None
):

    response = {

        "success": False,

        "message": message,

        "errors": errors

    }

    return jsonify(
        response
    ), status


# ==========================================================
# Pagination Response
# ==========================================================

def pagination_response(

        message,

        data,

        page,

        limit,

        total

):

    response = {

        "success": True,

        "message": message,

        "page": page,

        "limit": limit,

        "total_records": total,

        "data": data

    }

    return jsonify(
        response
    ), 200