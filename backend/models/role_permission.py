"""
===============================================================================
File: role_permission.py

Description:
    Association entity linking Roles and Permissions.

Purpose:
    Implements the many-to-many relationship between roles and permissions.

Relationship:

    Role
      │
      │ 1
      ▼
RolePermission
      ▲
      │ 1
      │
 Permission

Examples:
    Administrator  ---> user.create
    Administrator  ---> user.delete
    Developer      ---> training.start
    Analyst        ---> dashboard.view

Author:
    EthicEye
===============================================================================
"""

from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy import UniqueConstraint
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from models.base_entity import BaseEntity


class RolePermission(BaseEntity):
    """
    Association entity between Role and Permission.

    Each record represents one permission assigned to one role.
    """

    __tablename__ = "role_permissions"

    __table_args__ = (
        UniqueConstraint(
            "role_id",
            "permission_id",
            name="uq_role_permission",
        ),
    )

    # ------------------------------------------------------------------
    # Foreign Keys
    # ------------------------------------------------------------------

    role_id: Mapped[int] = mapped_column(
        ForeignKey("roles.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        comment="Associated role."
    )

    permission_id: Mapped[int] = mapped_column(
        ForeignKey("permissions.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        comment="Associated permission."
    )

    # ------------------------------------------------------------------
    # Relationships
    # ------------------------------------------------------------------

    role = relationship(
        "Role",
        back_populates="permissions",
    )

    permission = relationship(
        "Permission",
        back_populates="roles",
    )

    # ------------------------------------------------------------------
    # Representation
    # ------------------------------------------------------------------

    def __repr__(self) -> str:
        return (
            f"RolePermission("
            f"role_id={self.role_id}, "
            f"permission_id={self.permission_id}"
            f")"
        )