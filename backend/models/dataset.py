"""
Dataset ORM Model

Represents a logical dataset belonging to a category.

Examples:
----------
Category:
    Snatching

Dataset:
    Delhi Snatching Dataset

Future Dataset Versions:
    V1
    V2
    V3

Purpose:
----------
Groups multiple dataset versions together and acts as
the parent entity for training pipelines.
"""

from sqlalchemy import BigInteger
from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from database.base import Base
from models.base_model import AuditMixin


class Dataset(Base, AuditMixin):
    """
    Dataset entity.

    Each dataset belongs to exactly one category.
    """

    __tablename__ = "dataset"

    # Category reference
    categoryid: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("category.id"),
        nullable=False,
        index=True
    )

    # Dataset name
    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    # Optional description
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Dataset lifecycle status
    status: Mapped[str] = mapped_column(
        String(50),
        default="Active"
    )

    # Parent Category Relationship
    #
    # Allows:
    # dataset.category
    #
    # Example:
    # dataset.category.name
    #
    category = relationship(
        "Category",
        back_populates="datasets",
        lazy="joined"
    )


    # Child Dataset Versions
    #
    # Allows:
    # dataset.versions
    #
    # Example:
    # dataset.versions[0].versionnumber
    #
    versions = relationship(
        "DatasetVersion",
        back_populates="dataset",
        cascade="all, delete-orphan"
    )