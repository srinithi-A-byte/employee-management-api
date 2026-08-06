# ==========================================================
# File: app/__init__.py
# Purpose:
# Flask Application Factory
# ==========================================================

from flask import Flask

from flask_jwt_extended import JWTManager

from flasgger import Swagger

from app.config import Config

from app.database.session import (
    Base,
    engine
)

from app.routes.auth import (
    auth_bp
)

from app.routes.employee import (
    employee_bp
)

from app.utils.logger import (
    setup_logger
)


# ==========================================================
# JWT
# ==========================================================

jwt = JWTManager()


# ==========================================================
# Application Factory
# ==========================================================

def create_app():

    app = Flask(__name__)

    # ======================================================
    # Load Configuration
    # ======================================================

    app.config.from_object(Config)

    # ======================================================
    # Initialize JWT
    # ======================================================

    jwt.init_app(app)

    # ======================================================
    # Initialize Swagger
    # ======================================================

    Swagger(app)

    # ======================================================
    # Setup Logger
    # ======================================================

    app.logger = setup_logger()

    # ======================================================
    # Create Database Tables
    # ======================================================

    Base.metadata.create_all(
        bind=engine
    )

    # ======================================================
    # Register Blueprints
    # ======================================================

    app.register_blueprint(
        auth_bp
    )

    app.register_blueprint(
        employee_bp
    )

    # ======================================================
    # Home Route
    # ======================================================

    @app.route("/")
    def home():

        return {

            "message":
            "Employee Management API Running",

            "swagger":
            "/apidocs"

        }

    return app