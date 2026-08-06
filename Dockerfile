# ==========================================================
# File: Dockerfile
# Purpose:
# Docker Configuration
# ==========================================================

# Base Image

FROM python:3.12-slim

# Working Directory

WORKDIR /app

# Copy Requirements

COPY requirements.txt .

# Install Dependencies

RUN pip install --no-cache-dir -r requirements.txt

# Copy Project Files

COPY . .

# Expose Flask Port

EXPOSE 5000

# Start Application

CMD [
    "gunicorn",
    "--bind",
    "0.0.0.0:5000",
    "run:app"
]