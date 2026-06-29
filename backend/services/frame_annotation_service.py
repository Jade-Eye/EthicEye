"""
Frame Annotation Service

Responsible for:

- Creating annotations
- Retrieving annotations
- Validating frame images
- Validating label classes
- Validating bounding boxes
"""

from fastapi import HTTPException

from models.frame_annotation import (
    FrameAnnotation
)

from repositories.frame_annotation_repository import (
    FrameAnnotationRepository
)

from repositories.frame_image_repository import (
    FrameImageRepository
)

from repositories.label_class_repository import (
    LabelClassRepository
)


class FrameAnnotationService:
    """
    Business logic layer for frame annotations.
    """

    def __init__(self):

        # Annotation repository
        self.repository = (
            FrameAnnotationRepository()
        )

        # Frame image repository
        self.frame_image_repository = (
            FrameImageRepository()
        )

        # Label class repository
        self.label_class_repository = (
            LabelClassRepository()
        )

    def get_annotations(
        self,
        db
    ):
        """
        Return all annotations.
        """

        return self.repository.get_all(
            db
        )

    def get_frame_annotations(
        self,
        db,
        frame_id: int
    ):
        """
        Return annotations belonging
        to a specific frame.
        """

        return self.repository.get_by_frame(
            db,
            frame_id
        )

    def create_annotation( self, db, request ):
        """
        Create annotation.

        Validation performed:

        1. Frame image exists
        2. Label class exists
        3. Bounding box coordinates valid
        4. Bounding box inside image
        """

        # -------------------------------------------------
        # Validate frame image
        # -------------------------------------------------

        frame = (
            self.frame_image_repository
            .get_by_id(
                db,
                request.frameimageid
            )
        )

        if frame is None:
            raise HTTPException(
                status_code=404,
                detail="Frame image not found"
            )

        # -------------------------------------------------
        # Validate label class
        # -------------------------------------------------

        label = (
            self.label_class_repository
            .get_by_id(
                db,
                request.labelclassid
            )
        )

        if label is None:
            raise HTTPException(
                status_code=404,
                detail="Label class not found"
            )

        # -------------------------------------------------
        # Validate coordinates
        # -------------------------------------------------

        if request.bbox_xmin < 0:
            raise HTTPException(
                status_code=400,
                detail="bbox_xmin cannot be negative"
            )

        if request.bbox_ymin < 0:
            raise HTTPException(
                status_code=400,
                detail="bbox_ymin cannot be negative"
            )

        if request.bbox_xmax <= request.bbox_xmin:
            raise HTTPException(
                status_code=400,
                detail=(
                    "bbox_xmax must be greater "
                    "than bbox_xmin"
                )
            )

        if request.bbox_ymax <= request.bbox_ymin:
            raise HTTPException(
                status_code=400,
                detail=(
                    "bbox_ymax must be greater "
                    "than bbox_ymin"
                )
            )

        # -------------------------------------------------
        # Validate image boundaries
        # -------------------------------------------------

        if request.bbox_xmax > frame.width:
            raise HTTPException(
                status_code=400,
                detail=(
                    "Bounding box exceeds "
                    "image width"
                )
            )

        if request.bbox_ymax > frame.height:
            raise HTTPException(
                status_code=400,
                detail=(
                    "Bounding box exceeds "
                    "image height"
                )
            )
        
        # -------------------------------------------------
        # Prevent duplicate annotation
        # -------------------------------------------------

        existing = (
            self.repository.find_duplicate(
                db=db,
                frameimageid=request.frameimageid,
                labelclassid=request.labelclassid,
                bbox_xmin=request.bbox_xmin,
                bbox_ymin=request.bbox_ymin,
                bbox_xmax=request.bbox_xmax,
                bbox_ymax=request.bbox_ymax
            )
        )

        if existing is not None:
            raise HTTPException(
                status_code=400,
                detail="Identical annotation already exists"
            )


        # -------------------------------------------------
        # Create annotation
        # -------------------------------------------------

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
    
    """
    Return annotations belonging to one frame.
    """

    def get_by_frame(
        self,
        db,
        frame_id: int
    ):

        return (
            self.repository
            .get_by_frame(
                db,
                frame_id
            )
        )
    
    def delete_annotation(
    self,
    db,
    annotation_id: int
):

        annotation = (
            self.repository
            .get_by_id(
                db,
                annotation_id
            )
        )

        if annotation is None:

            raise HTTPException(
                status_code=404,
                detail=
                "Annotation not found"
            )

        self.repository.delete(
            db,
            annotation
        )

        return {
            "message":
            "Annotation deleted"
        }