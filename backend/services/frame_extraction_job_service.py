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

from datetime import datetime
from pathlib import Path

from services.frame_service import (
    FrameService
)

from pathlib import Path

from datetime import datetime

from services.duplicate_frame_service import (
    DuplicateFrameService
)


class FrameExtractionJobService:

    def __init__(self):

        self.video_repository = (
            VideoRepository()
        )

        self.job_repository = (
            FrameExtractionJobRepository()
        )

        self.frame_service = (
             FrameService()
        )
        self.duplicate_service = (
            DuplicateFrameService()
        )

        

    def get_jobs( self, db ):
        return self.job_repository.get_all(db)

    def create_job( self, db, request ):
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
    
    def execute_job( self, db, job_id: int ):
        """
        Execute frame extraction.
        """

        job = self.job_repository.get_by_id(
            db,
            job_id
        )

        if job is None:
            raise HTTPException(
                status_code=404,
                detail="Job not found"
            )

        video = self.video_repository.get_by_id(
            db,
            job.videoid
        )

        if video is None:
            raise HTTPException(
                status_code=404,
                detail="Video not found"
            )

        job.status = "Running"

        job.startedat = datetime.utcnow()

        self.job_repository.update(
            db,
            job
        )

        output_directory = (
            Path("../storage/extracted_frames")
            /
            f"dataset_version_{video.datasetversionid}"
            /
            f"job_{job.id}"
        )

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

        job.totalframesextracted = (
            result["saved_frames"]
        )

        job.remainingframes = (
            result["saved_frames"]
        )

        job.duplicateframesremoved = 0

        job.status = "Completed"

        job.completedat = (
            datetime.utcnow()
        )

        return self.job_repository.update(
            db,
            job
        )
    
    def execute_duplicate_removal(
        self,
        db,
        job_id: int
    ):
        """
        Remove duplicate frames from
        an already executed extraction job.
        """

        job = self.job_repository.get_by_id(
            db,
            job_id
        )

        if job is None:
            raise HTTPException(
                status_code=404,
                detail="Job not found"
            )

        frame_directory = (
            f"../storage/extracted_frames/"
            f"dataset_version_"
            f"{job.video.datasetversionid}/"
            f"job_{job.id}"
        )

        cleaned_directory = ( f"{frame_directory}_cleaned" )

        result = self.duplicate_service.remove_duplicates( frame_directory, cleaned_directory )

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