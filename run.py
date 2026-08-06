# ==========================================================
# File: run.py
# Purpose:
# Flask Application Entry Point
# ==========================================================

from app import create_app


# Create Flask Application

app = create_app()


# ==========================================================
# Run Development Server
# ==========================================================

if __name__ == "__main__":

    app.run(

        host="0.0.0.0",

        port=5000,

        debug=False

    )