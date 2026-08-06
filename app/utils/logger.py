# ==========================================================
# File: app/utils/logger.py
# Purpose:
# Application Logger
# ==========================================================

import logging

import os



def setup_logger():

    """
    Configure application logger.
    """

    # Create logs directory
    if not os.path.exists("logs"):

        os.makedirs("logs")


    logger = logging.getLogger("employee_app")

    logger.setLevel(logging.INFO)


    # Prevent duplicate handlers
    if logger.hasHandlers():

        return logger


    # Log format
    formatter = logging.Formatter(

        "%(asctime)s | %(levelname)s | %(filename)s | %(message)s"

    )


    # File Handler
    file_handler = logging.FileHandler(

        "logs/app.log"

    )

    file_handler.setFormatter(formatter)


    # Console Handler
    console_handler = logging.StreamHandler()

    console_handler.setFormatter(formatter)


    # Add handlers
    logger.addHandler(file_handler)

    logger.addHandler(console_handler)


    return logger