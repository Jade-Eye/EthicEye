"""
Dataset API Endpoints
"""

from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from database.connection import get_db

from services.dataset_service import DatasetService

from schemas.dataset_schema import (
    DatasetCreate,
    DatasetResponse
)

router = APIRouter(
    prefix="/api/datasets",
    tags=["Datasets"]
)

service = DatasetService()


@router.get(
    "",
    response_model=list[DatasetResponse]
)
def get_datasets(
    db: Session = Depends(get_db)
):
    """
    Retrieve all datasets.
    """

    return service.get_datasets(db)


@router.get(
    "/{dataset_id}",
    response_model=DatasetResponse
)
def get_dataset(
    dataset_id: int,
    db: Session = Depends(get_db)
):
    """
    Retrieve dataset by id.
    """

    return service.get_dataset(
        db,
        dataset_id
    )


@router.post(
    "",
    response_model=DatasetResponse
)
def create_dataset(
    request: DatasetCreate,
    db: Session = Depends(get_db)
):
    """
    Create new dataset.
    """

    return service.create_dataset(
        db,
        request
    )