"""
Video API Endpoints

Purpose
--------
Exposes Video operations through FastAPI.

Available Endpoints
-------------------
GET    /api/videos
GET    /api/videos/{video_id}
GET    /api/videos/datasetversion/{dataset_version_id}
POST   /api/videos

Future
------
POST   /api/videos/upload
DELETE /api/videos/{video_id}
"""

from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from database.connection import get_db

from services.video_service import VideoService

from schemas.video_schema import (
    VideoCreate,
    VideoResponse
)

from fastapi import UploadFile
from fastapi import File
from fastapi import Form

router = APIRouter(
    prefix="/api/videos",
    tags=["Videos"]
)

service = VideoService()


@router.get(
    "",
    response_model=list[VideoResponse]
)
def get_videos(
    db: Session = Depends(get_db)
):
    """
    Retrieve all videos.
    """

    return service.get_videos(db)


@router.get(
    "/{video_id}",
    response_model=VideoResponse
)
def get_video(
    video_id: int,
    db: Session = Depends(get_db)
):
    """
    Retrieve a single video.
    """

    return service.get_video(
        db,
        video_id
    )


@router.get(
    "/datasetversion/{dataset_version_id}",
    response_model=list[VideoResponse]
)
def get_dataset_version_videos(
    dataset_version_id: int,
    db: Session = Depends(get_db)
):
    """
    Retrieve all videos belonging
    to a Dataset Version.
    """

    return service.get_dataset_version_videos(
        db,
        dataset_version_id
    )


@router.post(
    "",
    response_model=VideoResponse
)
def create_video(
    request: VideoCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new video record.
    """

    return service.create_video(
        db,
        request
    )


@router.post(
    "/upload",
    response_model=VideoResponse
)
def upload_video(
    datasetversionid: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Upload a video file.
    """

    return service.upload_video(
        db,
        datasetversionid,
        file
    )