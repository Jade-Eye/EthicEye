"""
EthicEye Base Model Mixin

Purpose:
---------
Provides common columns that are shared by almost every
database entity in the system.

Benefits:
---------
1. Eliminates duplicate code.
2. Ensures consistent primary keys.
3. Provides automatic creation timestamps.
4. Provides automatic update timestamps.
5. Makes future migrations easier.

Used By:
---------
Category
Dataset
DatasetVersion
Video
TrainingJob
ModelVersion
InferenceTest
"""

from sqlalchemy import BigInteger
from sqlalchemy import DateTime
from sqlalchemy import func
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column


class AuditMixin:
    """
    Common audit fields inherited by all entities.
    """

    # Unique record identifier
    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True
    )

    # Record creation timestamp
    createdat: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.now()
    )

    # Last update timestamp
    updatedat: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now()
    )