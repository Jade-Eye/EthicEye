"""
Dataset Version ORM Model

Purpose
--------
Represents a frozen snapshot of a dataset.

Why?
-----
A dataset changes over time as more videos,
images and labels are added.

Instead of modifying old datasets directly,
EthicEye creates dataset versions.

Example
--------
Dataset:
    Delhi Snatching Dataset

Versions:
    V1
    V2
    V3

Future Relationships
--------------------
DatasetVersion
    => Videos
    => TrainingJobs
    => ModelVersions
    => InferenceTests
"""

from sqlalchemy import BigInteger
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from database.base import Base
from models.base_model import AuditMixin


class DatasetVersion(Base, AuditMixin):

    __tablename__ = "datasetversion"

    # Parent Dataset
    datasetid: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("dataset.id"),
        nullable=False,
        index=True
    )

    # Version Number
    versionnumber: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        index=True
    )

    # Dataset Statistics

    trainimagecount: Mapped[int] = mapped_column(
        Integer,
        default=0
    )

    validationimagecount: Mapped[int] = mapped_column(
        Integer,
        default=0
    )

    testimagecount: Mapped[int] = mapped_column(
        Integer,
        default=0
    )

    labelcount: Mapped[int] = mapped_column(
        Integer,
        default=0
    )

    # Developer Notes

    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Draft / Ready / Archived

    status: Mapped[str] = mapped_column(
        String(50),
        default="Draft"
    )

    # Parent Dataset

    dataset = relationship(
        "Dataset",
        back_populates="versions",
        lazy="joined"
    )

    # Videos associated with this dataset version
    videos = relationship(
        "Video",
        back_populates="datasetversion",
        cascade="all, delete-orphan"
    )