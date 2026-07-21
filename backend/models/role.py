"""
===============================================================================
File: role.py

Description:
    SQLAlchemy model representing a security role within EthicEye.

Purpose:
    A Role groups a set of permissions that can be assigned to users.
    Users may have one or more roles, and each role may contain one or
    more permissions.

Examples:
    - Super Administrator
    - Administrator
    - Security Officer
    - Developer
    - Analyst
    - Viewer

Relationships:
    Role
      ├── UserRole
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


class Role(BaseEntity):
    """
    Represents a security role within the application.

    A role is a collection of permissions. Users are assigned one or
    more roles to determine what actions they can perform.
    """

    __tablename__ = "roles"

    # ------------------------------------------------------------------
    # Basic Information
    # ------------------------------------------------------------------

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
        index=True,
        comment="Unique role name."
    )

    description: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
        comment="Optional description of the role."
    )

    # ------------------------------------------------------------------
    # Status
    # ------------------------------------------------------------------

    is_system: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
        comment="True if this is a built-in system role."
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        comment="Determines whether the role can be assigned."
    )

    # ------------------------------------------------------------------
    # Relationships
    # ------------------------------------------------------------------

    users = relationship(
        "UserRole",
        back_populates="role",
        cascade="all, delete-orphan",
    )

    permissions = relationship(
        "RolePermission",
        back_populates="role",
        cascade="all, delete-orphan",
    )

    # ------------------------------------------------------------------
    # Representation
    # ------------------------------------------------------------------

    def __repr__(self) -> str:
        """
        Returns a readable string representation of the role.
        """

        return (
            f"Role("
            f"id={self.id}, "
            f"name='{self.name}', "
            f"active={self.is_active}"
            f")"
        )