"""
===============================================================================
File: user_role.py

Description:
    Association entity linking Users and Roles.

Purpose:
    Implements the many-to-many relationship between users and roles.

Relationship:

    User
      │
      │ 1
      ▼
UserRole
      ▲
      │ 1
      │
     Role

Examples:
    Mohit        ---> Administrator
    Mohit        ---> Developer
    Alice        ---> Security Officer
    Bob          ---> Viewer

Author:
    EthicEye
===============================================================================
"""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import UniqueConstraint
from sqlalchemy import func
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from models.base_entity import BaseEntity


class UserRole(BaseEntity):
    """
    Association entity between User and Role.

    Each record represents one role assigned to one user.
    """

    __tablename__ = "user_roles"

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "role_id",
            name="uq_user_role",
        ),
    )

    # ------------------------------------------------------------------
    # Foreign Keys
    # ------------------------------------------------------------------

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        comment="Associated user."
    )

    role_id: Mapped[int] = mapped_column(
        ForeignKey("roles.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
        comment="Associated role."
    )

    # ------------------------------------------------------------------
    # Assignment Information
    # ------------------------------------------------------------------

    assigned_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        comment="Date and time when the role was assigned."
    )

    assigned_by: Mapped[int | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
        comment="User who assigned this role."
    )

    # ------------------------------------------------------------------
    # Relationships
    # ------------------------------------------------------------------

    user: Mapped["User"] = relationship(
        "User",
        foreign_keys=[user_id],
        back_populates="roles",
    )

    role: Mapped["Role"] = relationship(
        "Role",
        back_populates="users",
    )

    assigned_by_user: Mapped["User | None"] = relationship(
        "User",
        foreign_keys=[assigned_by],
    )

    # ------------------------------------------------------------------
    # Representation
    # ------------------------------------------------------------------

    def __repr__(self) -> str:
        return (
            f"UserRole("
            f"user_id={self.user_id}, "
            f"role_id={self.role_id}"
            f")"
        )