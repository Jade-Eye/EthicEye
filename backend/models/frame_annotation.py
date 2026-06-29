"""
Frame Annotation ORM Model

Stores object annotations for a frame image.

Example:

Frame:
    frame_000001.jpg

Label:
    PotentialSnatcher

Bounding Box:
    xmin=100
    ymin=120
    xmax=300
    ymax=500
"""

from sqlalchemy import BigInteger,ForeignKey,Integer


from sqlalchemy.orm import Mapped,mapped_column,relationship


from database.base import Base
from models.base_model import AuditMixin


class FrameAnnotation(Base, AuditMixin):

    __tablename__ = "frameannotation"

    frameimageid: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("frameimage.id"),
        nullable=False,
        index=True
    )
    frame_image = relationship(
        "FrameImage",
        back_populates="annotations"
    )
    labelclass = relationship(
        "LabelClass",
        lazy="joined"
    )

    labelclassid: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("labelclass.id"),
        nullable=False,
        index=True
    )

    bbox_xmin: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    bbox_ymin: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    bbox_xmax: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    bbox_ymax: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    frame = relationship(
        "FrameImage",
        lazy="joined"
    )

    label = relationship(
        "LabelClass",
        lazy="joined"
    )