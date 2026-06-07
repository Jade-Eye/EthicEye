"""
Frame Extraction Job Schemas

Purpose
--------
Request and Response models for
Frame Extraction Jobs.
"""

from decimal import Decimal

from pydantic import BaseModel


class FrameExtractionJobCreate(BaseModel):
    """
    Create extraction job request.
    """

    videoid: int

    extractionfps: Decimal


class FrameExtractionJobResponse(BaseModel):
    """
    Extraction job response model.
    """

    id: int

    videoid: int

    extractionfps: Decimal | None

    totalframesextracted: int | None

    duplicateframesremoved: int | None

    remainingframes: int | None

    status: str

    class Config:
        from_attributes = True