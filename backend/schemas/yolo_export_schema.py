"""
YOLO Export Schemas

Response returned after
exporting a dataset version
to YOLO format.
"""

from pydantic import BaseModel


class YoloExportResponse(
    BaseModel
):
    """
    Export result.
    """

    dataset_version_id: int

    images_exported: int

    export_path: str