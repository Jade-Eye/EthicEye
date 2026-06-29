"""
Dashboard Routes
"""

from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from database.connection import get_db

from schemas.dashboard_schema import (
    DashboardStatisticsResponse
)

from services.dashboard_service import (
    DashboardService
)

router = APIRouter(
    prefix="/api/dashboard",
    tags=["Dashboard"]
)

service = DashboardService()


@router.get(
    "/statistics",
    response_model=
    DashboardStatisticsResponse
)
def get_statistics(
    db: Session = Depends(get_db)
):

    return (
        service.get_statistics(
            db
        )
    )