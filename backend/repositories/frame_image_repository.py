"""
Frame Image Repository
"""

from sqlalchemy.orm import Session

from models.frame_image import FrameImage


class FrameImageRepository:

    def get_all(
        self,
        db: Session
    ):
        return (
            db.query(FrameImage)
            .all()
        )

    def get_by_job(
        self,
        db: Session,
        job_id: int
    ):
        return (
            db.query(FrameImage)
            .filter(
                FrameImage.frameextractionjobid == job_id
            )
            .all()
        )

    def create(
        self,
        db: Session,
        image: FrameImage
    ):
        db.add(image)

        db.commit()

        db.refresh(image)

        return image

    def create_many(
        self,
        db: Session,
        images: list[FrameImage]
    ):
        db.add_all(images)

        db.commit()