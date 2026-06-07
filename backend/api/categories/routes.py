from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from database.connection import get_db

from services.category_service import CategoryService

from schemas.category_schema import (
    CategoryCreate,
    CategoryResponse
)

router = APIRouter(
    prefix="/api/categories",
    tags=["Categories"]
)

service = CategoryService()


@router.get(
    "",
    response_model=list[CategoryResponse]
)
def get_categories(
    db: Session = Depends(get_db)
):
    return service.get_categories(db)


@router.post(
    "",
    response_model=CategoryResponse
)
def create_category(
    request: CategoryCreate,
    db: Session = Depends(get_db)
):
    return service.create_category(
        db,
        request
    )