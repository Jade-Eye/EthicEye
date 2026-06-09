"""
Frame Extraction Service

Responsible for extracting image frames from uploaded videos.

This service is used during dataset preparation before:
    - Image labeling
    - Duplicate frame removal
    - Train/Test split generation
    - Model training

Workflow:
    Video
        ↓
    Extract Frames
        ↓
    Remove Duplicates
        ↓
    Label Images
        ↓
    Train Model
"""

from pathlib import Path

import cv2


class FrameService:

    def extract_frames(
        self,
        video_path: str,
        output_directory: str,
        extraction_fps: float
    ) -> dict:
        """
        Extract frames from a video at a specified FPS.

        Parameters
        ----------
        video_path : str
            Absolute or relative path of the source video.

            Example:
            --------
            C:\\AI_Projects\\EthicEye\\storage\\uploaded_videos\\video.mp4

        output_directory : str
            Folder where extracted image frames
            will be stored.

            Example:
            --------
            storage/extracted_frames/video_1/

        extraction_fps : float
            Number of frames to save per second.

            Examples:
            ---------
            1.0  -> Save 1 frame every second

            0.5  -> Save 1 frame every 2 seconds

            2.0  -> Save 2 frames every second

        Returns
        -------
        dict

        Example:
        --------
        {
            "saved_frames": 120,
            "removed_duplicates": 0,
            "remaining_frames": 120
        }

        Notes
        -----
        Duplicate removal is NOT performed here.

        The value of "removed_duplicates"
        will remain 0 until the Duplicate
        Removal Service is implemented.
        """

        # ---------------------------------------------------------
        # Create output folder if it does not already exist.
        #
        # parents=True:
        #     Automatically creates missing parent folders.
        #
        # exist_ok=True:
        #     Avoids exception if folder already exists.
        # ---------------------------------------------------------
        Path(output_directory).mkdir(
            parents=True,
            exist_ok=True
        )

        # ---------------------------------------------------------
        # Open video using OpenCV.
        #
        # OpenCV supports:
        #     mp4
        #     avi
        #     mov
        #     mkv
        #     and many other formats.
        # ---------------------------------------------------------
        capture = cv2.VideoCapture(
            video_path
        )

        # ---------------------------------------------------------
        # Verify video was opened successfully.
        #
        # Common reasons for failure:
        #     1. Wrong file path
        #     2. Missing file
        #     3. Unsupported codec
        #     4. Corrupted video
        # ---------------------------------------------------------
        if not capture.isOpened():

            raise Exception(
                f"Unable to open video: {video_path}"
            )

        # ---------------------------------------------------------
        # Retrieve original FPS of video.
        #
        # Example:
        #     30 FPS
        #
        # Means:
        #     30 frames are displayed every second.
        # ---------------------------------------------------------
        original_fps = capture.get(
            cv2.CAP_PROP_FPS
        )

        # ---------------------------------------------------------
        # Validate FPS.
        #
        # If FPS is zero or negative,
        # OpenCV failed to read video metadata.
        # ---------------------------------------------------------
        if original_fps <= 0:

            capture.release()

            raise Exception(
                "Invalid video FPS."
            )

        # ---------------------------------------------------------
        # Calculate frame interval.
        #
        # Example:
        # --------
        # Original Video FPS = 30
        #
        # Extraction FPS = 1
        #
        # Interval = 30
        #
        # Save every 30th frame.
        # ---------------------------------------------------------
        frame_interval = int(
            original_fps / extraction_fps
        )

        # Safety check.
        if frame_interval <= 0:
            frame_interval = 1

        # ---------------------------------------------------------
        # Tracks total frames read from video.
        # ---------------------------------------------------------
        frame_count = 0

        # ---------------------------------------------------------
        # Tracks total frames saved to disk.
        # ---------------------------------------------------------
        saved_count = 0

        print("=" * 80)
        print("FRAME EXTRACTION STARTED")
        print("VIDEO PATH :", video_path)
        print("OUTPUT DIR :", output_directory)
        print("ORIGINAL FPS :", original_fps)
        print("TARGET FPS :", extraction_fps)
        print("FRAME INTERVAL :", frame_interval)
        print("=" * 80)

        # ---------------------------------------------------------
        # Read video frame-by-frame.
        #
        # Loop continues until end of video.
        # ---------------------------------------------------------
        while True:

            success, frame = capture.read()

            # -----------------------------------------------------
            # End of video reached.
            # -----------------------------------------------------
            if not success:
                break

            # -----------------------------------------------------
            # Save frame only at required interval.
            #
            # Example:
            #
            # frame_interval = 30
            #
            # Saves:
            #     frame 0
            #     frame 30
            #     frame 60
            #     frame 90
            # -----------------------------------------------------
            if frame_count % frame_interval == 0:

                # -------------------------------------------------
                # Generate image filename.
                #
                # Example:
                #     frame_000001.jpg
                #     frame_000002.jpg
                # -------------------------------------------------
                filename = (
                    f"frame_{saved_count:06d}.jpg"
                )

                filepath = (
                    Path(output_directory)
                    / filename
                )

                # -------------------------------------------------
                # Save frame as JPEG image.
                # -------------------------------------------------
                cv2.imwrite(
                    str(filepath),
                    frame
                )

                saved_count += 1

            frame_count += 1

        # ---------------------------------------------------------
        # Release video resources.
        #
        # Important:
        # Prevents file lock issues.
        # ---------------------------------------------------------
        capture.release()

        print("=" * 80)
        print("FRAME EXTRACTION COMPLETED")
        print("TOTAL VIDEO FRAMES READ :", frame_count)
        print("TOTAL IMAGES SAVED :", saved_count)
        print("=" * 80)

        # ---------------------------------------------------------
        # Return extraction statistics.
        #
        # Future phases will update:
        #     removed_duplicates
        #     remaining_frames
        # after duplicate removal.
        # ---------------------------------------------------------
        return {
            "saved_frames": saved_count,
            "removed_duplicates": 0,
            "remaining_frames": saved_count
        }