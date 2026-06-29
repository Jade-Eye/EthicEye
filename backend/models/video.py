"""
Video ORM Model

Purpose
--------
Represents a raw surveillance or training video
uploaded into EthicEye Studio.

A video belongs to exactly one Dataset Version.

Future Workflow
---------------
Video
    ↓
Frame Extraction
    ↓
Dataset Split
    ↓
YOLO Training

Examples
--------
metro_station.mp4
bus_stop.mp4
market_area.mp4
"""

from decimal import Decimal

from sqlalchemy import BigInteger
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import Numeric
from sqlalchemy import String
from sqlalchemy import Text

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from database.base import Base
from models.base_model import AuditMixin


class Video(Base, AuditMixin):
    """
    Raw uploaded video.
    """

    __tablename__ = "video"

    # Parent Dataset Version
    datasetversionid: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("datasetversion.id"),
        nullable=False,
        index=True
    )

    # Original filename
    filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Physical storage path
    filepath: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Video duration in seconds
    durationseconds: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    # Frames per second
    fps: Mapped[Decimal | None] = mapped_column(
        Numeric(10, 2),
        nullable=True
    )

    # Resolution
    width: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    height: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    # File size in MB
    filesizemb: Mapped[Decimal | None] = mapped_column(
        Numeric(10, 2),
        nullable=True
    )

    # Uploaded / Processing / Completed
    status: Mapped[str] = mapped_column(
        String(50),
        default="Uploaded"
    )

    # Parent Dataset Version
    datasetversion = relationship(
        "DatasetVersion",
        back_populates="videos",
        lazy="joined"
    )