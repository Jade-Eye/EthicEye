"""
Training Job API Routes
"""

from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from database.connection import (
    get_db
)

from schemas.training_job_schema import (
    TrainingJobCreate,
    TrainingJobResponse
)

from services.training_job_service import (
    TrainingJobService
)

router = APIRouter(
    prefix="/api/training-jobs",
    tags=["Training Jobs"]
)

service = (
    TrainingJobService()
)


@router.get(
    "",
    response_model=list[
        TrainingJobResponse
    ]
)
def get_jobs(
    db: Session = Depends(get_db)
):
    """
    Retrieve all training jobs.
    """

    return service.get_jobs(
        db
    )


@router.post(
    "",
    response_model=TrainingJobResponse
)
def create_job(
    request: TrainingJobCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new training job.
    """

    return service.create_job(
        db,
        request
    )