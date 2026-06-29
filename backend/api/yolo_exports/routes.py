"""
YOLO Export API Routes
"""

from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from sqlalchemy.orm import Session

from database.connection import get_db

from services.dataset_service import DatasetService

from schemas.yolo_export_schema import (
    YoloExportResponse
)

from services.yolo_export_service import (
    YoloExportService
)


router = APIRouter(
    prefix="/api/yolo-exports",
    tags=["YOLO Exports"]
)


# ---------------------------------------------------------
# Export Dataset Version
#
# Converts:
#
# FrameImage
# FrameAnnotation
# LabelClass
#
# into YOLO dataset structure:
#
# images/
# labels/
# data.yaml
#
# Returns export location.
# ---------------------------------------------------------
@router.post(
    "/dataset-version/{dataset_version_id}",
    response_model=YoloExportResponse
)
def export_dataset_version(
    dataset_version_id: int,
    db: Session = Depends(get_db)
):
    """
    Export a dataset version
    into YOLO format.
    """

    service = YoloExportService()

    result = service.export_dataset_version(
        db,
        dataset_version_id
    )

    return result