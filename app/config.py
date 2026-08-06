# ==========================================================
# File: app/config.py
# Purpose:
# Application Configuration
# ==========================================================

import os

from dotenv import load_dotenv


# Load .env file

load_dotenv()


class Config:

    # ======================================================
    # Database
    # ======================================================

    DATABASE_URL = os.getenv(
        "DATABASE_URL"
    )


    # ======================================================
    # JWT
    # ======================================================

    JWT_SECRET_KEY = os.getenv(
        "JWT_SECRET_KEY"
    )


    JWT_ACCESS_TOKEN_EXPIRES = False


    # ======================================================
    # Flask
    # ======================================================

    DEBUG = True


    # ======================================================
    # Swagger
    # ======================================================

    SWAGGER = {

        "title":
        "Employee Management API",

        "version":
        "1.0.0",

        "uiversion":
        3,

        "description":
        "Employee Management Backend API",

        "securityDefinitions": {

            "Bearer": {

                "type":
                "apiKey",

                "name":
                "Authorization",

                "in":
                "header",

                "description":
                "Enter: Bearer <JWT Token>"

            }

        }

    }