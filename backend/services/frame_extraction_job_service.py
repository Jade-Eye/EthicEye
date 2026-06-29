"""
Frame Extraction Job Service
"""

from datetime import datetime
from pathlib import Path

import cv2

from fastapi import HTTPException

from models.frame_extraction_job import (
    FrameExtractionJob
)

from models.frame_image import (
    FrameImage
)

from repositories.video_repository import (
    VideoRepository
)

from repositories.frame_extraction_job_repository import (
    FrameExtractionJobRepository
)

from repositories.frame_image_repository import (
    FrameImageRepository
)

from services.frame_service import (
    FrameService
)

from services.duplicate_frame_service import (
    DuplicateFrameService
)


class FrameExtractionJobService:
    """
    Handles creation and execution
    of frame extraction jobs.
    """

    def __init__(self):

        self.video_repository = (
            VideoRepository()
        )

        self.job_repository = (
            FrameExtractionJobRepository()
        )

        self.frame_image_repository = (
            FrameImageRepository()
        )

        self.frame_service = (
            FrameService()
        )

        self.duplicate_service = (
            DuplicateFrameService()
        )

    # -----------------------------------------------------
    # Get all jobs
    # -----------------------------------------------------

    def get_jobs(
        self,
        db
    ):
        return self.job_repository.get_all(db)

    # -----------------------------------------------------
    # Create job
    # -----------------------------------------------------

    def create_job(
        self,
        db,
        request
    ):
        """
        Create a frame extraction job.
        """

        video = (
            self.video_repository.get_by_id(
                db,
                request.videoid
            )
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

    # -----------------------------------------------------
    # Execute extraction
    # -----------------------------------------------------

    def execute_job(
        self,
        db,
        job_id: int
    ):
        """
        Extract frames from video and
        register every extracted image
        inside FrameImage table.
        """

        # ---------------------------------------------
        # Validate job
        # ---------------------------------------------

        job = (
            self.job_repository.get_by_id(
                db,
                job_id
            )
        )

        if job is None:
            raise HTTPException(
                status_code=404,
                detail="Job not found"
            )

        # ---------------------------------------------
        # Validate video
        # ---------------------------------------------

        video = (
            self.video_repository.get_by_id(
                db,
                job.videoid
            )
        )

        if video is None:
            raise HTTPException(
                status_code=404,
                detail="Video not found"
            )
        

        # ---------------------------------------------
        # Prevent re-execution
        # ---------------------------------------------

        if job.status == "Completed":
            raise HTTPException(
                status_code=400,
                detail="Job already executed"
            )

        existing_images = (
            self.frame_image_repository
            .get_by_job(
                db,
                job.id
            )
        )

        if existing_images:
            raise HTTPException(
                status_code=400,
                detail=(
                    "Frames already registered "
                    "for this extraction job"
                )
            )

        # ---------------------------------------------
        # Mark running
        # ---------------------------------------------

        job.status = "Running"

        job.startedat = datetime.utcnow()

        self.job_repository.update(
            db,
            job
        )

        # ---------------------------------------------
        # Output directory
        # ---------------------------------------------

        output_directory = (
            Path("../storage/extracted_frames")
            /
            f"dataset_version_{video.datasetversionid}"
            /
            f"job_{job.id}"
        )

        # ---------------------------------------------
        # Extract frames
        # ---------------------------------------------

        result = (
            self.frame_service.extract_frames(
                video_path=video.filepath,
                output_directory=str(
                    output_directory
                ),
                extraction_fps=float(
                    job.extractionfps
                )
            )
        )

        # ---------------------------------------------
        # Register frame images
        # ---------------------------------------------

        images = []

        for image_path in output_directory.glob(
            "*.jpg"
        ):

            image = cv2.imread(
                str(image_path)
            )

            if image is None:
                continue

            height, width = (
                image.shape[:2]
            )

            images.append(
                FrameImage(
                    frameextractionjobid=job.id,
                    filename=image_path.name,
                    filepath=str(image_path),
                    width=width,
                    height=height,
                    annotationstatus="Pending"
                )
            )

        if images:

            self.frame_image_repository.create_many(
                db,
                images
            )

        # ---------------------------------------------
        # Update job statistics
        # ---------------------------------------------

        job.totalframesextracted = (
            result["saved_frames"]
        )

        job.duplicateframesremoved = (
            result["removed_duplicates"]
        )

        job.remainingframes = (
            result["remaining_frames"]
        )

        job.status = "Completed"

        job.completedat = (
            datetime.utcnow()
        )

        return self.job_repository.update(
            db,
            job
        )

    # -----------------------------------------------------
    # Remove duplicate frames
    # -----------------------------------------------------

    def execute_duplicate_removal(
        self,
        db,
        job_id: int
    ):
        """
        Remove duplicate images
        after extraction.
        """

        job = (
            self.job_repository.get_by_id(
                db,
                job_id
            )
        )

        if job is None:
            raise HTTPException(
                status_code=404,
                detail="Job not found"
            )

        video = (
            self.video_repository.get_by_id(
                db,
                job.videoid
            )
        )

        if video is None:
            raise HTTPException(
                status_code=404,
                detail="Video not found"
            )

        frame_directory = (
            Path("../storage/extracted_frames")
            /
            f"dataset_version_{video.datasetversionid}"
            /
            f"job_{job.id}"
        )

        cleaned_directory = (
            Path(
                f"{frame_directory}_cleaned"
            )
        )

        result = (
            self.duplicate_service
            .remove_duplicates(
                str(frame_directory),
                str(cleaned_directory)
            )
        )

        job.duplicateframesremoved = (
            result["duplicates_removed"]
        )

        job.remainingframes = (
            result["remaining_frames"]
        )

        self.job_repository.update(
            db,
            job
        )

        return {
            "jobid": job.id,
            "duplicatesremoved":
                result["duplicates_removed"],
            "remainingframes":
                result["remaining_frames"]
        }
