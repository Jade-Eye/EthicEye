"""
Category ORM Model

Represents a detection category.

Examples:
---------
- Snatching
- Theft
- Harassment
- Fire

Relationships:
--------------
Category -> Dataset(s)
"""

from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from database.base import Base
from models.base_model import AuditMixin


class Category(Base, AuditMixin):
    """
    Category entity.

    A category is the highest-level grouping
    for all datasets and models.
    """

    __tablename__ = "category"

    # Category name
    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    # Optional description
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Active / Inactive / Archived
    status: Mapped[str] = mapped_column(
        String(50),
        default="Active"
    )

    # One category can contain many datasets
    datasets = relationship(
        "Dataset",
        back_populates="category",
        cascade="all, delete-orphan"
    )