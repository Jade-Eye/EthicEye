"""
YOLO Export Service

Purpose
-------
Converts annotated FrameImage records and FrameAnnotation
records into a YOLO-compatible dataset.

Generated Structure
-------------------

storage/yolo_exports/

dataset_version_1/

├── images/
│   ├── frame_000001.jpg
│   ├── frame_000002.jpg
│
├── labels/
│   ├── frame_000001.txt
│   ├── frame_000002.txt
│
└── data.yaml

YOLO Annotation Format
----------------------

class_id center_x center_y width height

All values are normalized (0-1).
"""

from pathlib import Path
import shutil

from fastapi import HTTPException

from repositories.dataset_version_repository import (
    DatasetVersionRepository
)

from repositories.frame_image_repository import (
    FrameImageRepository
)

from repositories.label_class_repository import (
    LabelClassRepository
)
from repositories.frame_annotation_repository import (
    FrameAnnotationRepository
)

class YoloExportService:

    def __init__(self):

        self.dataset_version_repository = (
            DatasetVersionRepository()
        )

        self.frame_image_repository = (
            FrameImageRepository()
        )

        self.label_class_repository = (
            LabelClassRepository()
        )
        self.frame_annotation_repository = (
            FrameAnnotationRepository()
        )

    def export_dataset_version(
        self,
        db,
        dataset_version_id: int
    ):
        """
        Export dataset version
        into YOLO format.
        """

        # --------------------------------------------------
        # Validate dataset version
        # --------------------------------------------------

        dataset_version = (
            self.dataset_version_repository
            .get_by_id(
                db,
                dataset_version_id
            )
        )

        if dataset_version is None:
            raise HTTPException(
                status_code=404,
                detail="Dataset version not found"
            )

        # --------------------------------------------------
        # Create export folder structure
        # --------------------------------------------------

        export_root = (
            Path("../storage/yolo_exports")
            /
            f"dataset_version_{dataset_version_id}"
        )

        images_dir = (
            export_root / "images"
        )

        labels_dir = (
            export_root / "labels"
        )

        images_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        labels_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        # --------------------------------------------------
        # Load all frame images
        # --------------------------------------------------

        frame_images = (
            self.frame_image_repository
            .get_by_dataset_version(
                db,
                dataset_version_id
            )
        )

        exported_images = 0

        # --------------------------------------------------
        # Export every image
        # --------------------------------------------------

        for frame in frame_images:

            source_image = Path(
                frame.filepath
            )

            if not source_image.exists():
                continue

            destination_image = (
                images_dir
                /
                source_image.name
            )

            # Copy image into YOLO dataset
            shutil.copy2(
                source_image,
                destination_image
            )

            exported_images += 1

            # ----------------------------------------------
            # Generate YOLO label file
            # ----------------------------------------------

            label_file = (
                labels_dir
                /
                f"{source_image.stem}.txt"
            )

            with open(
                label_file,
                "w",
                encoding="utf-8"
            ) as writer:
                annotations = (
                        self.frame_annotation_repository
                        .get_by_frame(
                            db,
                            frame.id
                        )
                )
                print(
                            f"Frame={frame.id} "
                            f"Annotations={len(annotations)}"
                )

                for annotation in annotations:

                    # --------------------------------------
                    # Convert bbox to YOLO format
                    # --------------------------------------
                    print(f"Exporting annotation " 
                          f" for frame {frame.id} ")

                    image_width = frame.width
                    image_height = frame.height

                    xmin = annotation.bbox_xmin
                    ymin = annotation.bbox_ymin

                    xmax = annotation.bbox_xmax
                    ymax = annotation.bbox_ymax

                    box_width = (
                        xmax - xmin
                    )

                    box_height = (
                        ymax - ymin
                    )

                    center_x = (
                        xmin + box_width / 2
                    )

                    center_y = (
                        ymin + box_height / 2
                    )

                    # --------------------------------------
                    # Normalize
                    # --------------------------------------

                    center_x /= image_width

                    center_y /= image_height

                    box_width /= image_width

                    box_height /= image_height

                    # --------------------------------------
                    # YOLO class id
                    #
                    # We use:
                    #
                    # labelclass.id - 1
                    #
                    # because YOLO classes start
                    # at 0 not 1.
                    # --------------------------------------

                    class_id = (
                        annotation.labelclassid
                        - 1
                    )

                    writer.write(
                        f"{class_id} "
                        f"{center_x:.6f} "
                        f"{center_y:.6f} "
                        f"{box_width:.6f} "
                        f"{box_height:.6f}\n"
                    )

        # --------------------------------------------------
        # Generate data.yaml
        # --------------------------------------------------

        self._generate_yaml(
            db,
            export_root
        )

        return {
            "dataset_version_id":
                dataset_version_id,

            "export_path":
                str(export_root),

            "images_exported":
                exported_images
        }

    def _generate_yaml(
        self,
        db,
        export_root: Path
    ):
        """
        Generate YOLO data.yaml
        """

        labels = (
            self.label_class_repository
            .get_all(db)
        )

        yaml_file = (
            export_root
            /
            "data.yaml"
        )

        with open(
            yaml_file,
            "w",
            encoding="utf-8"
        ) as writer:

            writer.write(
                f"path: {export_root.name}\n"
            )

            writer.write(
                "train: images\n"
            )

            writer.write(
                "val: images\n"
            )

            writer.write(
                "\n"
            )

            writer.write(
                "names:\n"
            )

            for index, label in enumerate(labels):

                writer.write(
                    f"  {index}: "
                    f"{label.name.lower()}\n"
                )