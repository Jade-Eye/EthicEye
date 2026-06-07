"""
Frame Extraction Job Service
"""

from fastapi import HTTPException

from models.frame_extraction_job import (
    FrameExtractionJob
)

from repositories.video_repository import (
    VideoRepository
)

from repositories.frame_extraction_job_repository import (
    FrameExtractionJobRepository
)


class FrameExtractionJobService:

    def __init__(self):

        self.video_repository = (
            VideoRepository()
        )

        self.job_repository = (
            FrameExtractionJobRepository()
        )

    def get_jobs(
        self,
        db
    ):
        return self.job_repository.get_all(db)

    def create_job(
        self,
        db,
        request
    ):
        """
        Validate video exists
        before creating extraction job.
        """

        video = self.video_repository.get_by_id(
            db,
            request.videoid
        )

        if video is None:
            raise HTTPException(
                status_code=404,
                detail="Video not found"
            )

        job = FrameExtractionJob(
            videoid=request.videoid,
            extractionfps=request.extractionfps
        )

        return self.job_repository.create(
            db,
            job
        )