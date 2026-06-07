"""
Dataset Service

Purpose:
---------
Contains business logic for Dataset operations.
"""

from fastapi import HTTPException

from models.dataset import Dataset
from repositories.dataset_repository import DatasetRepository
from repositories.category_repository import CategoryRepository


class DatasetService:

    def __init__(self):
        self.dataset_repository = DatasetRepository()
        self.category_repository = CategoryRepository()

    def get_datasets(
        self,
        db
    ):
        return self.dataset_repository.get_all(db)

    def get_dataset(
        self,
        db,
        dataset_id: int
    ):
        dataset = self.dataset_repository.get_by_id(
            db,
            dataset_id
        )

        if dataset is None:
            raise HTTPException(
                status_code=404,
                detail="Dataset not found"
            )

        return dataset

    def create_dataset(
        self,
        db,
        request
    ):
        """
        Validate category existence
        before creating dataset.
        """

        category = self.category_repository.get_by_id(
            db,
            request.categoryid
        )

        if category is None:
            raise HTTPException(
                status_code=404,
                detail="Category not found"
            )

        dataset = Dataset(
            categoryid=request.categoryid,
            name=request.name,
            description=request.description
        )

        return self.dataset_repository.create(
            db,
            dataset
        )