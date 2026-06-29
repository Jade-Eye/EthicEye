"""
Training Job ORM Model

Purpose
-------
Represents a model training request.

Workflow
--------

Dataset Version
      ↓
Training Job
      ↓
YOLO Training
      ↓
Model Version
      ↓
Inference Testing

A TrainingJob stores:

• Dataset Version used
• Model type
• Training parameters
• Training status
• Start/End timestamps

Actual model files will be tracked
inside ModelVersion.
"""

from sqlalchemy import BigInteger
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from database.base import Base
from models.base_model import AuditMixin
from datetime import datetime

class TrainingJob(Base, AuditMixin):

    __tablename__ = "trainingjob"

    # ---------------------------------------------------------
    # Dataset Version
    #
    # Dataset being used for training.
    # ---------------------------------------------------------
    datasetversionid: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("datasetversion.id"),
        nullable=False,
        index=True
    )

    # ---------------------------------------------------------
    # Model Information
    #
    # Example:
    #     snatching_detector_v1
    #
    # Model Type:
    #     YOLOv8n
    #     YOLOv8s
    #     YOLOv11n
    # ---------------------------------------------------------
    modelname: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    modeltype: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # ---------------------------------------------------------
    # Training Parameters
    # ---------------------------------------------------------
    epochs: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    batchsize: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    imagewidth: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    imageheight: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    # ---------------------------------------------------------
    # Status
    #
    # Pending
    # Running
    # Completed
    # Failed
    # ---------------------------------------------------------
    status: Mapped[str] = mapped_column(
        String(50),
        default="Pending"
    )

    # ---------------------------------------------------------
    # Training Timestamps
    # ---------------------------------------------------------
    trainingstartedat: Mapped[DateTime | None] = (
        mapped_column(DateTime,
            nullable=True
        )
    )

    trainingcompletedat: Mapped[DateTime | None] = (
        mapped_column(DateTime,
            nullable=True
        )
    )

    # ---------------------------------------------------------
    # Navigation
    # ---------------------------------------------------------
    dataset_version = relationship(
        "DatasetVersion",
        lazy="joined"
    )