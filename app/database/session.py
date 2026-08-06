# ==========================================================
# File: app/database/session.py
# Purpose:
# SQLAlchemy Database Configuration
# ==========================================================

from contextlib import contextmanager

from sqlalchemy import create_engine

from sqlalchemy.orm import (
    sessionmaker,
    declarative_base
)

from app.config import Config


# ==========================================================
# Database Engine
# ==========================================================

engine = create_engine(

    Config.DATABASE_URL,

    pool_pre_ping=True,

    echo=False

)


# ==========================================================
# Session Factory
# ==========================================================

SessionLocal = sessionmaker(

    autocommit=False,

    autoflush=False,

    bind=engine

)


# ==========================================================
# Base Model
# ==========================================================

Base = declarative_base()


# ==========================================================
# Dependency
# ==========================================================

def get_db():

    db = SessionLocal()

    try:

        yield db

    finally:

        db.close()


# ==========================================================
# Context Manager
#
# Usage:
#
# with get_session() as db:
#     employees = get_all_employees(db)
# ==========================================================

@contextmanager
def get_session():

    db = SessionLocal()

    try:

        yield db

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()


