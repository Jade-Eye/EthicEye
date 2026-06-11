"""
Frame Image Schemas
"""

from pydantic import BaseModel


class FrameImageResponse(BaseModel):

    id: int

    frameextractionjobid: int

    filename: str

    filepath: str

    width: int | None

    height: int | None

    annotationstatus: str

    class Config:
        from_attributes = True