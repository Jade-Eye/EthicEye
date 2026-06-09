"""
Frame Extraction Job Repository
"""

from sqlalchemy.orm import Session

from models.frame_extraction_job import (
    FrameExtractionJob
)


class FrameExtractionJobRepository:

    def get_all(
        self,
        db: Session
    ):
        return (
            db.query(FrameExtractionJob)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        job_id: int
    ):
        return (
            db.query(FrameExtractionJob)
            .filter(
                FrameExtractionJob.id == job_id
            )
            .first()
        )

    def create(
        self,
        db: Session,
        job: FrameExtractionJob
    ):
        db.add(job)

        db.commit()

        db.refresh(job)

        return job
    
    """
    Update existing job.
    """
    def update(
        self,
        db: Session,
        job: FrameExtractionJob
    ):
        db.commit()

        db.refresh(job)

        return job