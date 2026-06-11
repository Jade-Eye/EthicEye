"""
Frame Image Service
"""

from repositories.frame_image_repository import (
    FrameImageRepository
)


class FrameImageService:

    def __init__(self):

        self.repository = (
            FrameImageRepository()
        )

    def get_images(
        self,
        db
    ):
        return self.repository.get_all(db)

    def get_images_by_job(
        self,
        db,
        job_id: int
    ):
        return self.repository.get_by_job(
            db,
            job_id
        )