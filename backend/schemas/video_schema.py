"""
Video API Schemas

Purpose
--------
Defines request and response models used by
Video API endpoints.

Notes
-----
Actual video files will be uploaded later
using UploadFile.

For now this schema supports CRUD operations
and metadata storage.
"""

from decimal import Decimal

from pydantic import BaseModel


class VideoCreate(BaseModel):
    """
    Request model used when creating
    a video record.

    Currently used for CRUD testing.

    Later:
        filepath will be generated automatically
        after file upload.
    """

    datasetversionid: int

    filename: str

    filepath: str

    durationseconds: int | None = None

    fps: Decimal | None = None

    width: int | None = None

    height: int | None = None

    filesizemb: Decimal | None = None


class VideoUpdate(BaseModel):
    """
    Request model used when updating
    video metadata.
    """

    filename: str

    status: str


class VideoResponse(BaseModel):
    """
    Response model returned by API.
    """

    id: int

    datasetversionid: int

    filename: str

    filepath: str

    durationseconds: int | None = None

    fps: Decimal | None = None

    width: int | None = None

    height: int | None = None

    filesizemb: Decimal | None = None

    status: str

    class Config:
        from_attributes = True