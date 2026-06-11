"""
Frame Annotation Repository
"""

from sqlalchemy.orm import Session

from models.frame_annotation import (
    FrameAnnotation
)


class FrameAnnotationRepository:

    def get_all(
        self,
        db: Session
    ):
        return (
            db.query(FrameAnnotation)
            .all()
        )

    def get_by_frame(
        self,
        db: Session,
        frame_id: int
    ):
        return (
            db.query(FrameAnnotation)
            .filter(
                FrameAnnotation.frameimageid == frame_id
            )
            .all()
        )

    def create(
        self,
        db: Session,
        annotation: FrameAnnotation
    ):
        db.add(annotation)

        db.commit()

        db.refresh(annotation)

        return annotation

    def delete(
        self,
        db: Session,
        annotation: FrameAnnotation
    ):
        db.delete(annotation)

        db.commit()