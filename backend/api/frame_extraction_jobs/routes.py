"""
Frame Extraction Job Endpoints
"""

from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from database.connection import get_db

from services.frame_extraction_job_service import (
    FrameExtractionJobService
)

from schemas.frame_extraction_job_schema import (
    FrameExtractionJobCreate,
    FrameExtractionJobResponse
)

router = APIRouter(
    prefix="/api/frame-extraction-jobs",
    tags=["Frame Extraction Jobs"]
)

service = FrameExtractionJobService()


@router.get(
    "",
    response_model=list[
        FrameExtractionJobResponse
    ]
)
def get_jobs(
    db: Session = Depends(get_db)
):
    return service.get_jobs(db)


@router.post(
    "",
    response_model=FrameExtractionJobResponse
)
def create_job(
    request: FrameExtractionJobCreate,
    db: Session = Depends(get_db)
):
    return service.create_job(
        db,
        request
    )

@router.post(
    "/{job_id}/execute",
    response_model=FrameExtractionJobResponse
)
def execute_job(
    job_id: int,
    db: Session = Depends(get_db)
):
    return service.execute_job(
        db,
        job_id
    )

@router.post(
    "/{job_id}/remove-duplicates"
)
def remove_duplicates(
    job_id: int,
    db: Session = Depends(get_db)
):
    return (
        service
        .execute_duplicate_removal(
            db,
            job_id
        )
    )