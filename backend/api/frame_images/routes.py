from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from database.connection import get_db

from services.frame_image_service import (
    FrameImageService
)

from schemas.frame_image_schema import (
    FrameImageResponse
)

router = APIRouter(
    prefix="/api/frame-images",
    tags=["Frame Images"]
)

service = FrameImageService()


@router.get(
    "",
    response_model=list[FrameImageResponse]
)
def get_images(
    db: Session = Depends(get_db)
):
    return service.get_images(db)


@router.get(
    "/job/{job_id}",
    response_model=list[FrameImageResponse]
)
def get_job_images(
    job_id: int,
    db: Session = Depends(get_db)
):
    return service.get_images_by_job(
        db,
        job_id
    )