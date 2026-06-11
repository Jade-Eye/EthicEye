from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from database.connection import get_db

from services.label_class_service import (
    LabelClassService
)

from schemas.label_class_schema import (
    LabelClassCreate,
    LabelClassResponse
)

router = APIRouter(
    prefix="/api/label-classes",
    tags=["Label Classes"]
)

service = LabelClassService()


@router.get(
    "",
    response_model=list[LabelClassResponse]
)
def get_labels(
    db: Session = Depends(get_db)
):
    return service.get_labels(db)


@router.post(
    "",
    response_model=LabelClassResponse
)
def create_label(
    request: LabelClassCreate,
    db: Session = Depends(get_db)
):
    return service.create_label(
        db,
        request
    )


@router.get(
    "/category/{category_id}",
    response_model=list[LabelClassResponse]
)
def get_by_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    return service.get_labels_by_category(
        db,
        category_id
    )