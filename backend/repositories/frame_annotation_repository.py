"""
Frame Annotation Repository
"""

from sqlalchemy.orm import Session

from models.frame_annotation import (
    FrameAnnotation
)


class FrameAnnotationRepository:

    def get_all( self, db: Session ):
        return (
            db.query(FrameAnnotation)
            .all()
        )

    def get_by_frame( self, db: Session, frame_id: int ):
        return (
            db.query(FrameAnnotation)
            .filter(
                FrameAnnotation.frameimageid == frame_id
            )
            .all()
        )

    def create( self, db: Session, annotation: FrameAnnotation ):
        db.add(annotation)

        db.commit()

        db.refresh(annotation)

        return annotation

    def delete( self, db: Session, annotation: FrameAnnotation ):
        db.delete(annotation)

        db.commit()
    

    def find_duplicate( self, db, frameimageid, labelclassid, bbox_xmin, bbox_ymin, bbox_xmax, bbox_ymax ):
        return (
            db.query(FrameAnnotation)
            .filter(
                FrameAnnotation.frameimageid == frameimageid,
                FrameAnnotation.labelclassid == labelclassid,
                FrameAnnotation.bbox_xmin == bbox_xmin,
                FrameAnnotation.bbox_ymin == bbox_ymin,
                FrameAnnotation.bbox_xmax == bbox_xmax,
                FrameAnnotation.bbox_ymax == bbox_ymax
            )
            .first()
        )
    
    def get_by_id(
    self,
    db,
    annotation_id: int
):
        return (
            db.query(FrameAnnotation)
            .filter(
                FrameAnnotation.id
                ==
                annotation_id
            )
            .first()
        )