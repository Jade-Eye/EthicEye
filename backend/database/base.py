"""
Base SQLAlchemy model.

All ORM entities inherit from Base.
"""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass