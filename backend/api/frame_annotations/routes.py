"""
Frame Annotation Routes
"""

from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from database.connection import get_db

from services.frame_annotation_service import (
    FrameAnnotationService
)

from schemas.frame_annotation_schema import (
    FrameAnnotationCreate,
    FrameAnnotationResponse
)

router = APIRouter(
    prefix="/api/frame-annotations",
    tags=["Frame Annotations"]
)

service = (
    FrameAnnotationService()
)


@router.get(
    "",
    response_model=list[
        FrameAnnotationResponse
    ]
)
def get_annotations(
    db: Session = Depends(get_db)
):
    return service.get_annotations(
        db
    )


@router.post(
    "",
    response_model=FrameAnnotationResponse
)
def create_annotation(
    request: FrameAnnotationCreate,
    db: Session = Depends(get_db)
):
    return service.create_annotation(
        db,
        request
    )


@router.get(
    "/frame/{frame_id}",
    response_model=list[
        FrameAnnotationResponse
    ]
)
def get_frame_annotations(
    frame_id: int,
    db: Session = Depends(get_db)
):
    return service.get_frame_annotations(
        db,
        frame_id
    )


"""
Get annotations for a specific frame.
"""

@router.get(
    "/frame/{frame_id}",
    response_model=list[
        FrameAnnotationResponse
    ]
)
def get_by_frame(
    frame_id: int,
    db: Session = Depends(get_db)
):

    return (
        service.get_by_frame(
            db,
            frame_id
        )
    )

@router.delete(
    "/{annotation_id}"
)
def delete_annotation(
    annotation_id: int,
    db: Session = Depends(get_db)
):

    return (
        service.delete_annotation(
            db,
            annotation_id
        )
    )