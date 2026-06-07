"""
Dataset API Schemas

Purpose:
---------
Defines request and response contracts for Dataset APIs.

Used By:
---------
- FastAPI Request Validation
- Swagger Documentation
- API Responses
"""

from pydantic import BaseModel


class DatasetCreate(BaseModel):
    """
    Request model used to create a dataset.
    """

    categoryid: int
    name: str
    description: str | None = None


class DatasetUpdate(BaseModel):
    """
    Request model used to update a dataset.
    """

    name: str
    description: str | None = None
    status: str


class DatasetResponse(BaseModel):
    """
    Response model returned to API consumers.
    """

    id: int
    categoryid: int
    name: str
    description: str | None = None
    status: str

    class Config:
        from_attributes = True