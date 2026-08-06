# app/__init__.py

# ==========================================================
# File: app/__init__.py
# Purpose:
# Flask Application Factory
# Register Config, Database, JWT and Blueprints
# ==========================================================

from flask import Flask
from flask_jwt_extended import JWTManager

from app.config import Config
from app.database.session import Base, engine

from app.routes.employee import employee_bp
from app.routes.auth import auth_bp

from app.utils.logger import setup_logger


# JWT Manager
jwt = JWTManager()


def create_app():
    """
    Flask Application Factory
    """

    app = Flask(__name__)

    # Load Configuration
    app.config.from_object(Config)

    # Initialize JWT
    jwt.init_app(app)

    # Setup Logger
    app.logger = setup_logger()

    # Create Database Tables
    Base.metadata.create_all(bind=engine)

    # Register Blueprints
    app.register_blueprint(auth_bp, url_prefix="/api")
    app.register_blueprint(employee_bp, url_prefix="/api")

    # Home Route
    @app.route("/")
    def home():
        return {
            "status": "success",
            "message": "Employee Management API is Running",
            "version": "1.0.0"
        }, 200

    return app