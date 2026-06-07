"""
Dataset Version Repository
"""

from sqlalchemy.orm import Session

from models.dataset_version import DatasetVersion


class DatasetVersionRepository:

    def get_all(
        self,
        db: Session
    ):
        return db.query(DatasetVersion).all()

    def get_by_id(
        self,
        db: Session,
        version_id: int
    ):
        return (
            db.query(DatasetVersion)
            .filter(
                DatasetVersion.id == version_id
            )
            .first()
        )

    def create(
        self,
        db: Session,
        version: DatasetVersion
    ):
        db.add(version)

        db.commit()

        db.refresh(version)

        return version