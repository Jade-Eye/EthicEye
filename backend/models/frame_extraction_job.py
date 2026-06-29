"""
Frame Extraction Job ORM Model

Purpose
--------
Tracks execution of a frame extraction process.

Workflow
--------
Video
    ↓
Frame Extraction Job
    ↓
Frames Generated
    ↓
Duplicate Removal
    ↓
Dataset Split

This table stores extraction statistics and
job execution status.
"""

from datetime import datetime
from decimal import Decimal

from sqlalchemy import BigInteger
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import Numeric
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from database.base import Base
from models.base_model import AuditMixin


class FrameExtractionJob(Base, AuditMixin):
    """
    Frame Extraction Job Entity.
    """

    __tablename__ = "frameextractionjob"

    # Parent Video
    videoid: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("video.id"),
        nullable=False,
        index=True
    )

    # Effective extraction FPS
    extractionfps: Mapped[Decimal | None] = mapped_column(
        Numeric(10, 2),
        nullable=True
    )

    # Statistics

    totalframesextracted: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    duplicateframesremoved: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    remainingframes: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    # Pending / Running / Completed / Failed
    status: Mapped[str] = mapped_column(
        String(50),
        default="Pending"
    )

    startedat: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    completedat: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    # Parent Video Relationship
    video = relationship(
        "Video",
        lazy="joined"
    )