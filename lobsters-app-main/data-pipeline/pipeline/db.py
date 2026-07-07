"""
============================================================
DATABASE CONNECTION — db.py
============================================================
Responsibility: Creates the SQLAlchemy engine and session that
the rest of the pipeline uses to talk to lobsters.db.

This is plumbing, not business logic — you only need to
understand it, not necessarily write all of it from scratch.
Some of it is already done for you. Read the TODOs carefully.
============================================================
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from pipeline.models import Base

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "lobsters.db")
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = sessionmaker(bind=engine)


def init_db():
    """
    Creates all tables defined in models.py if they don't already exist.
    Safe to call multiple times — it won't duplicate or wipe tables.
    """
    Base.metadata.create_all(bind=engine)


def get_session():
    """
    Returns a new SQLAlchemy session for talking to the database.
    """
    return SessionLocal()
