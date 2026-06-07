"""
Video Repository

Purpose
--------
Handles all direct database operations
for Video entities.

Responsibilities
----------------
- Create video records
- Retrieve videos
- Retrieve videos by Dataset Version
- Update videos
- Delete videos

Notes
-----
This layer should contain ONLY database logic.

Business rules belong in:
    services/video_service.py
"""

from sqlalchemy.orm import Session

from models.video import Video


class VideoRepository:
    """
    Repository responsible for
    Video database operations.
    """

    def get_all(
        self,
        db: Session
    ):
        """
        Retrieve all videos.

        Returns
        -------
        list[Video]
        """

        return db.query(Video).all()

    def get_by_id(
        self,
        db: Session,
        video_id: int
    ):
        """
        Retrieve a video by primary key.

        Parameters
        ----------
        video_id : int

        Returns
        -------
        Video | None
        """

        return (
            db.query(Video)
            .filter(Video.id == video_id)
            .first()
        )

    def get_by_dataset_version(
        self,
        db: Session,
        dataset_version_id: int
    ):
        """
        Retrieve all videos belonging
        to a Dataset Version.

        Example
        -------
        Dataset Version V1

        ├── metro.mp4
        ├── market.mp4
        └── busstop.mp4
        """

        return (
            db.query(Video)
            .filter(
                Video.datasetversionid
                == dataset_version_id
            )
            .all()
        )

    def create(
        self,
        db: Session,
        video: Video
    ):
        """
        Insert new video record.
        """

        db.add(video)

        db.commit()

        db.refresh(video)

        return video

    def update(
        self,
        db: Session,
        video: Video
    ):
        """
        Persist video modifications.
        """

        db.commit()

        db.refresh(video)

        return video

    def delete(
        self,
        db: Session,
        video: Video
    ):
        """
        Remove video record.
        """

        db.delete(video)

        db.commit()