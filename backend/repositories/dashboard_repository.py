"""
Dashboard Repository

Provides dashboard statistics.
"""

from models.category import Category
from models.dataset import Dataset
from models.dataset_version import DatasetVersion
from models.video import Video
from models.frame_image import FrameImage
from models.frame_annotation import FrameAnnotation
from models.training_job import TrainingJob


class DashboardRepository:

    def get_statistics(
        self,
        db
    ):
        """
        Return dashboard counts.
        """

        return {

            "categories":
                db.query(
                    Category
                ).count(),

            "datasets":
                db.query(
                    Dataset
                ).count(),

            "datasetversions":
                db.query(
                    DatasetVersion
                ).count(),

            "videos":
                db.query(
                    Video
                ).count(),

            "frames":
                db.query(
                    FrameImage
                ).count(),

            "annotations":
                db.query(
                    FrameAnnotation
                ).count(),

            "trainingjobs":
                db.query(
                    TrainingJob
                ).count()
        }