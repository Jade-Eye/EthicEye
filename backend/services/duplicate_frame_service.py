"""
Duplicate Frame Removal Service

Removes visually identical or near-identical
frames extracted from videos.

Uses perceptual hashing.
"""

from pathlib import Path

from PIL import Image

import imagehash


class DuplicateFrameService:

    def remove_duplicates(
        self,
        source_directory: str,
        output_directory: str,
        threshold: int = 5
    ) -> dict:
        """
        Remove duplicate images.

        Parameters
        ----------
        source_directory:
            Extracted frame folder.

        output_directory:
            Unique images folder.

        threshold:
            Hash difference threshold.

        Returns
        -------
        dict
        """

        Path(output_directory).mkdir(
            parents=True,
            exist_ok=True
        )

        images = sorted(
            Path(source_directory).glob("*.jpg")
        )

        hashes = []

        saved_count = 0

        duplicate_count = 0

        for image_path in images:

            image = Image.open(
                image_path
            )

            current_hash = (
                imagehash.average_hash(
                    image
                )
            )

            is_duplicate = False

            for existing_hash in hashes:

                difference = (
                    current_hash
                    - existing_hash
                )

                if difference <= threshold:

                    is_duplicate = True

                    break

            if is_duplicate:

                duplicate_count += 1

                continue

            hashes.append(
                current_hash
            )

            destination = (
                Path(output_directory)
                / image_path.name
            )

            image.save(
                destination
            )

            saved_count += 1

        return {
            "duplicates_removed":
                duplicate_count,

            "remaining_frames":
                saved_count
        }