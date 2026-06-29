"""
Frame Image ORM Model

Represents a single extracted image.

Created automatically after
frame extraction completes.
"""

from sqlalchemy import BigInteger,ForeignKey,String

from sqlalchemy.orm import Mapped,mapped_column,relationship


from database.base import Base
from models.base_model import AuditMixin


class FrameImage(Base, AuditMixin):

    __tablename__ = "frameimage"

    # Parent extraction job
    frameextractionjobid: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("frameextractionjob.id"),
        nullable=False,
        index=True
    )

    # Image filename
    filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    # --------------------------------------------------
    # All annotations belonging to this image
    # --------------------------------------------------
    annotations = relationship(
        "FrameAnnotation",
        back_populates="frame_image",
        cascade="all, delete-orphan"
    )


    # Physical path
    filepath: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    # Image dimensions
    width: Mapped[int | None] = mapped_column(
        nullable=True
    )

    height: Mapped[int | None] = mapped_column(
        nullable=True
    )

    # Pending / Annotated
    annotationstatus: Mapped[str] = mapped_column(
        String(50),
        default="Pending"
    )

    # Navigation
    extraction_job = relationship(
        "FrameExtractionJob",
        lazy="joined"
    )