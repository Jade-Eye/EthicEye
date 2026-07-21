"""
EthicEye Base Entity

Every database entity inherits from this class.

Inheritance:

DeclarativeBase
        │
        ▼
Base
        │
        ▼
BaseEntity
        │
        ├── User
        ├── Role
        ├── Dataset
        ├── Video
        ├── TrainingJob
        └── ...
Notes:
------
- Inherits SQLAlchemy's DeclarativeBase.
- Combines the shared audit fields from BaseModelMixin.
- Marked as abstract so SQLAlchemy does not create a table for it.
"""

from database.base import Base
from models.base_model import BaseModelMixin


class BaseEntity(Base, BaseModelMixin):
    """
    Base class for every SQLAlchemy entity.
    """

    __abstract__ = True