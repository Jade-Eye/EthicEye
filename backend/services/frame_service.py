"""
Frame Extraction Service

Purpose
--------
Responsible for extracting image frames
from uploaded videos.

Workflow
--------
Video
    ↓
Frame Extraction Job
    ↓
OpenCV Processing
    ↓
Save Frames
    ↓
Update Statistics
"""

from pathlib import Path

import cv2


class FrameService:
    """
    Frame extraction engine.
    """

    def extract_frames(
        self,
        video_path: str,
        output_directory: str,
        extraction_fps: float
    ) -> int:
        """
        Extract frames from a video.

        Parameters
        ----------
        video_path : str
            Source video path.

        output_directory : str
            Target image folder.

        extraction_fps : float
            Frames to save per second.

        Returns
        -------
        int
            Number of frames extracted.
        """

        Path(output_directory).mkdir(
            parents=True,
            exist_ok=True
        )

        capture = cv2.VideoCapture(
            video_path
        )

        if not capture.isOpened():
            raise Exception(
                f"Unable to open video: {video_path}"
            )

        original_fps = capture.get(
            cv2.CAP_PROP_FPS
        )

        if original_fps <= 0:
            raise Exception(
                "Invalid video FPS."
            )

        frame_interval = int(
            original_fps / extraction_fps
        )

        frame_count = 0

        saved_count = 0

        while True:

            success, frame = capture.read()

            if not success:
                break

            if frame_count % frame_interval == 0:

                filename = (
                    f"frame_{saved_count:06d}.jpg"
                )

                filepath = (
                    Path(output_directory)
                    / filename
                )

                cv2.imwrite(
                    str(filepath),
                    frame
                )

                saved_count += 1

            frame_count += 1

        capture.release()

        return saved_count