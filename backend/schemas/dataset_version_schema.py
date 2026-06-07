"""
Dataset Version Schemas
"""

from pydantic import BaseModel


class DatasetVersionCreate(BaseModel):

    datasetid: int
    versionnumber: int
    notes: str | None = None


class DatasetVersionResponse(BaseModel):

    id: int
    datasetid: int

    versionnumber: int

    trainimagecount: int
    validationimagecount: int
    testimagecount: int

    labelcount: int

    notes: str | None

    status: str

    class Config:
        from_attributes = True