"""
Frame Annotation Service
"""

from fastapi import HTTPException

from models.frame_annotation import (
    FrameAnnotation
)

from repositories.frame_annotation_repository import (
    FrameAnnotationRepository
)


class FrameAnnotationService:

    def __init__(self):

        self.repository = (
            FrameAnnotationRepository()
        )

    def get_annotations(
        self,
        db
    ):
        return self.repository.get_all(db)

    def get_frame_annotations(
        self,
        db,
        frame_id: int
    ):
        return self.repository.get_by_frame(
            db,
            frame_id
        )

    def create_annotation(
        self,
        db,
        request
    ):

        annotation = FrameAnnotation(
            frameimageid=request.frameimageid,
            labelclassid=request.labelclassid,
            bbox_xmin=request.bbox_xmin,
            bbox_ymin=request.bbox_ymin,
            bbox_xmax=request.bbox_xmax,
            bbox_ymax=request.bbox_ymax
        )

        return self.repository.create(
            db,
            annotation
        )