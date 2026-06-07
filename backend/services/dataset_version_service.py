"""
Dataset Version Service
"""

from fastapi import HTTPException

from models.dataset_version import DatasetVersion

from repositories.dataset_repository import DatasetRepository
from repositories.dataset_version_repository import DatasetVersionRepository


class DatasetVersionService:

    def __init__(self):

        self.dataset_repository = DatasetRepository()

        self.version_repository = DatasetVersionRepository()

    def get_versions(
        self,
        db
    ):
        return self.version_repository.get_all(db)

    def create_version(
        self,
        db,
        request
    ):

        dataset = self.dataset_repository.get_by_id(
            db,
            request.datasetid
        )

        if dataset is None:
            raise HTTPException(
                status_code=404,
                detail="Dataset not found"
            )

        version = DatasetVersion(
            datasetid=request.datasetid,
            versionnumber=request.versionnumber,
            notes=request.notes
        )

        return self.version_repository.create(
            db,
            version
        )