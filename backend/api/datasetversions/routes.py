"""
Dataset Version Endpoints
"""

from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from database.connection import get_db

from services.dataset_version_service import DatasetVersionService

from schemas.dataset_version_schema import (
    DatasetVersionCreate,
    DatasetVersionResponse
)

router = APIRouter(
    prefix="/api/datasetversions",
    tags=["Dataset Versions"]
)

service = DatasetVersionService()


@router.get(
    "",
    response_model=list[DatasetVersionResponse]
)
def get_versions(
    db: Session = Depends(get_db)
):
    return service.get_versions(db)


@router.post(
    "",
    response_model=DatasetVersionResponse
)
def create_version(
    request: DatasetVersionCreate,
    db: Session = Depends(get_db)
):
    return service.create_version(
        db,
        request
    )