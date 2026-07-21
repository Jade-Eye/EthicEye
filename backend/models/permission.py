"""
===============================================================================
File: permission.py

Description:
    SQLAlchemy model representing a single permission within EthicEye.

Purpose:
    Permissions define individual actions that may be granted to a role.

Examples:
    user.create
    user.update
    camera.view
    dataset.upload
    training.start
    model.deploy

Relationships:
    Permission
        └── RolePermission

Author:
    EthicEye
===============================================================================
"""

from __future__ import annotations

from sqlalchemy import Boolean
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from models.base_entity import BaseEntity


class Permission(BaseEntity):
    """
    Represents a single application permission.

    Permissions are grouped into roles using the RolePermission table.
    Users never receive permissions directly.
    """

    __tablename__ = "permissions"

    # ------------------------------------------------------------------
    # Permission Information
    # ------------------------------------------------------------------

    name: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False,
        index=True,
        comment="Unique permission name."
    )

    description: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
        comment="Human-readable permission description."
    )

    module: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
        comment="Application module that owns this permission."
    )

    # ------------------------------------------------------------------
    # Status
    # ------------------------------------------------------------------

    is_system: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        comment="Indicates whether this is a built-in permission."
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        comment="Determines whether the permission can be used."
    )

    # ------------------------------------------------------------------
    # Relationships
    # ------------------------------------------------------------------

    roles = relationship(
        "RolePermission",
        back_populates="permission",
        cascade="all, delete-orphan",
    )

    # ------------------------------------------------------------------
    # Representation
    # ------------------------------------------------------------------

    def __repr__(self) -> str:
        """
        Returns a readable string representation.
        """

        return (
            f"Permission("
            f"id={self.id}, "
            f"name='{self.name}', "
            f"module='{self.module}'"
            f")"
        )