"""
Dataset Repository

Purpose:
---------
Handles all direct database operations
for Dataset entities.
"""

from sqlalchemy.orm import Session

from models.dataset import Dataset


class DatasetRepository:

    def get_all(
        self,
        db: Session
    ):
        """
        Retrieve all datasets.
        """

        return db.query(Dataset).all()

    def get_by_id(
        self,
        db: Session,
        dataset_id: int
    ):
        """
        Retrieve dataset by primary key.
        """

        return (
            db.query(Dataset)
            .filter(Dataset.id == dataset_id)
            .first()
        )

    def create(
        self,
        db: Session,
        dataset: Dataset
    ):
        """
        Insert dataset into database.
        """

        db.add(dataset)
        db.commit()
        db.refresh(dataset)

        return dataset

    def update(
        self,
        db: Session,
        dataset: Dataset
    ):
        """
        Persist dataset changes.
        """

        db.commit()
        db.refresh(dataset)

        return dataset

    def delete(
        self,
        db: Session,
        dataset: Dataset
    ):
        """
        Delete dataset record.
        """

        db.delete(dataset)
        db.commit()