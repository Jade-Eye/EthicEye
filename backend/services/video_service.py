"""
Video Service

Purpose
--------
Contains all business logic related to Video entities.

Responsibilities
----------------
- Validate Dataset Version existence
- Prevent duplicate videos
- Create video records
- Retrieve videos
- Retrieve videos by Dataset Version

Notes
-----
Database operations belong in repositories.

Business validation belongs here.
"""

from fastapi import HTTPException

from models.video import Video

from repositories.video_repository import VideoRepository
from repositories.dataset_version_repository import (
    DatasetVersionRepository
)

from pathlib import Path
from decimal import Decimal

import cv2

from fastapi import UploadFile
from fastapi import HTTPException


class VideoService:
    """
    Video business logic layer.
    """

    def __init__(self):

        self.video_repository = VideoRepository()

        self.dataset_version_repository = (
            DatasetVersionRepository()
        )

    def get_videos(
        self,
        db
    ):
        """
        Retrieve all videos.
        """

        return self.video_repository.get_all(db)

    def get_video(
        self,
        db,
        video_id: int
    ):
        """
        Retrieve a single video.
        """

        video = self.video_repository.get_by_id(
            db,
            video_id
        )

        if video is None:
            raise HTTPException(
                status_code=404,
                detail="Video not found"
            )

        return video

    def get_dataset_version_videos(
        self,
        db,
        dataset_version_id: int
    ):
        """
        Retrieve all videos belonging
        to a Dataset Version.
        """

        return self.video_repository.get_by_dataset_version(
            db,
            dataset_version_id
        )

    def create_video(
        self,
        db,
        request
    ):
        """
        Create a video record.

        Validation Steps
        ----------------
        1. Verify Dataset Version exists.
        2. Verify filename is unique within version.
        3. Create video record.
        """

        # Verify Dataset Version exists

        dataset_version = (
            self.dataset_version_repository
            .get_by_id(
                db,
                request.datasetversionid
            )
        )

        if dataset_version is None:
            raise HTTPException(
                status_code=404,
                detail="Dataset Version not found"
            )

        # Check duplicate filename

        existing_videos = (
            self.video_repository
            .get_by_dataset_version(
                db,
                request.datasetversionid
            )
        )

        for video in existing_videos:

            if (
                video.filename.lower()
                ==
                request.filename.lower()
            ):
                raise HTTPException(
                    status_code=400,
                    detail=(
                        "Video filename already exists "
                        "within this Dataset Version."
                    )
                )

        # Create video entity

        video = Video(
            datasetversionid=request.datasetversionid,

            filename=request.filename,

            filepath=request.filepath,

            durationseconds=request.durationseconds,

            fps=request.fps,

            width=request.width,

            height=request.height,

            filesizemb=request.filesizemb
        )

        return self.video_repository.create(
            db,
            video
        )

    def upload_video(
    self,
    db,
    datasetversionid: int,
    file: UploadFile
        ):
        """
        Upload video and automatically
        extract metadata.
        """

    # Validate Dataset Version

        dataset_version = ( self.dataset_version_repository
            .get_by_id(
                db,
                datasetversionid
            )
        )

        if dataset_version is None:
            raise HTTPException(
                status_code=404,
                detail="Dataset Version not found"
            )

        # Create storage directory

        target_directory = Path(
            f"../storage/uploaded_videos/dataset_version_{datasetversionid}"
        )

        target_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        file_path = (
            target_directory
            / file.filename
        )

        # Save file

        with open(
            file_path,
            "wb"
        ) as buffer:

            buffer.write(
                file.file.read()
            )

        # Read metadata

        capture = cv2.VideoCapture(
            str(file_path)
        )

        fps = capture.get(
            cv2.CAP_PROP_FPS
        )

        frame_count = capture.get(
            cv2.CAP_PROP_FRAME_COUNT
        )

        width = int(
            capture.get(
                cv2.CAP_PROP_FRAME_WIDTH
            )
        )

        height = int(
            capture.get(
                cv2.CAP_PROP_FRAME_HEIGHT
            )
        )

        duration = 0

        if fps > 0:
            duration = int(
                frame_count / fps
            )

        capture.release()

        file_size_mb = (
            file_path.stat().st_size
            / (1024 * 1024)
        )

        # Create Video Entity

        video = Video(
            datasetversionid=datasetversionid,

            filename=file.filename,

            filepath=str(file_path),

            durationseconds=duration,

            fps=Decimal(str(round(fps, 2))),

            width=width,

            height=height,

            filesizemb=Decimal(
                str(round(file_size_mb, 2))
            )
        )

        return self.video_repository.create(
            db,
            video
        )