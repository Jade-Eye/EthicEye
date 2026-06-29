"""
Label Class ORM Model

Represents annotation labels available
for a specific Category.

Examples
--------
Category : Snatching

Labels:
    pedestrian
    motorcycle
    bag
    mobile_phone

    potential_snatcher
    potential_victim

    snatcher
    victim

    accomplice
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


class LabelClass(Base, AuditMixin):
    """
    Label class definition.

    Each label belongs to one category.
    """

    __tablename__ = "labelclass"

    # Parent category
    categoryid: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("category.id"),
        nullable=False,
        index=True
    )

    # Label name
    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Optional description
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Object / Role / Event
    labeltype: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    # Active / Inactive
    status: Mapped[str] = mapped_column(
        String(50),
        default="Active"
    )

    # Navigation property
    category = relationship(
        "Category",
        lazy="joined"
    )
    """
        Hex color used for annotation rendering.

        Examples:
            #FF0000
            #3498DB
            #9B59B6
    """

    color: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="#FF0000"
    )
    