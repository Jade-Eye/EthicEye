"""
Label Class Schemas
"""

from pydantic import BaseModel
from typing import Optional


class LabelClassCreate(BaseModel):

    categoryid: int

    name: str

    description: Optional[str] = None

    labeltype: str

    color: str = "#FF0000"


class LabelClassUpdate(BaseModel):

    name: str

    description: Optional[str] = None

    labeltype: str
    
    color: str

    status: str


class LabelClassResponse(BaseModel):

    id: int

    categoryid: int

    name: str

    description: Optional[str]

    labeltype: str

    status: str
    
    color: str

    class Config:
        from_attributes = True