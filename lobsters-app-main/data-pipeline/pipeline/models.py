"""
============================================================
SHARED DATABASE MODELS — models.py
============================================================
This file defines the database schema using SQLAlchemy ORM.

WHO USES THIS FILE:
  - The Data Engineer imports it to know what columns to fill in
    when saving posts to the database.
  - The Backend Developer imports it to query posts out of the
    database for the API.

This file is SHARED — both the pipeline and the backend point
at the same models.py and the same lobsters.db SQLite file.
============================================================
"""

from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    post_id = Column(String, unique=True, nullable=False)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    score = Column(Integer, nullable=False)
    num_comments = Column(Integer, nullable=False)
    url = Column(String, nullable=False)
    permalink = Column(String, nullable=False)
    created_utc = Column(Float, nullable=False)
    fetched_at = Column(DateTime, nullable=False)

    def __repr__(self):
        return f"<Post id={self.id} title={self.title[:30]!r} score={self.score}>"
