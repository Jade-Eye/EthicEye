"""
Dataset API Schemas

Defines request and response contracts
for Dataset endpoints.
"""

from pydantic import BaseModel


class DatasetCreate(BaseModel):
    """
    Request model used when creating a dataset.
    """

    categoryid: int
    name: str
    description: str | None = None


class DatasetResponse(BaseModel):
    """
    Dataset response model.
    """

    id: int
    categoryid: int
    name: str
    description: str | None
    status: str

    class Config:
        from_attributes = True