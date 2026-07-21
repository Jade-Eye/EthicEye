"""
===============================================================================
File: user.py

Description:
    SQLAlchemy model representing an authenticated user.

Purpose:
    This is the central identity model of the EthicEye platform.

Responsibilities:
    • Authentication
    • Authorization (through Roles)
    • Profile Information
    • Security
    • Account Status

Relationships:

User
 ├── UserRole
 ├── RefreshToken
 ├── UserSession
 └── AuditLog

Author:
    EthicEye
===============================================================================
"""

from __future__ import annotations

from datetime import datetime
from enum import Enum

from sqlalchemy import Boolean
from sqlalchemy import DateTime
from sqlalchemy import Enum as SqlEnum
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from models.base_entity import BaseEntity


# ============================================================================
# User Status Enumeration
# ============================================================================

class UserStatus(str, Enum):
    """
    Represents the current account status.
    """

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    LOCKED = "LOCKED"
    SUSPENDED = "SUSPENDED"


# ============================================================================
# User Model
# ============================================================================

class User(BaseEntity):
    """
    Represents an authenticated application user.

    A user may have one or more roles.

    Passwords are NEVER stored directly.
    Only Argon2 password hashes are stored.
    """

    __tablename__ = "users"

    # ----------------------------------------------------------------------
    # Login Information
    # ----------------------------------------------------------------------

    username: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
        index=True,
        comment="Unique username."
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
        index=True,
        comment="Unique email address."
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment="Argon2 password hash."
    )

    # ----------------------------------------------------------------------
    # Profile Information
    # ----------------------------------------------------------------------

    first_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    last_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    phone_number: Mapped[str | None] = mapped_column(
        String(25),
        nullable=True,
    )

    profile_image: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    # ----------------------------------------------------------------------
    # Account Status
    # ----------------------------------------------------------------------

    status: Mapped[UserStatus] = mapped_column(
        SqlEnum(UserStatus),
        default=UserStatus.ACTIVE,
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    is_verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    # ----------------------------------------------------------------------
    # Security Information
    # ----------------------------------------------------------------------

    failed_login_attempts: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    last_login: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    password_changed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    # ----------------------------------------------------------------------
    # Soft Delete
    # ----------------------------------------------------------------------

    is_deleted: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    # ----------------------------------------------------------------------
    # Relationships
    # ----------------------------------------------------------------------

    roles: Mapped[list["UserRole"]] = relationship(
        "UserRole",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    refresh_tokens: Mapped[list["RefreshToken"]] = relationship(
        "RefreshToken",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    sessions: Mapped[list["UserSession"]] = relationship(
        "UserSession",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    audit_logs: Mapped[list["AuditLog"]] = relationship(
        "AuditLog",
        back_populates="user",
    )

    # ----------------------------------------------------------------------
    # Representation
    # ----------------------------------------------------------------------

    def __repr__(self) -> str:
        """
        Returns a readable representation of the user.
        """

        return (
            f"User("
            f"id={self.id}, "
            f"username='{self.username}', "
            f"email='{self.email}'"
            f")"
        )