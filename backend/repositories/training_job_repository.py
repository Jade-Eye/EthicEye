"""
Training Job Repository

Purpose
-------
Handles all database operations
for TrainingJob entities.

Contains NO business logic.

Business validation belongs in:
    training_job_service.py
"""

from sqlalchemy.orm import Session

from models.training_job import (
    TrainingJob
)


class TrainingJobRepository:

    def get_all(
        self,
        db: Session
    ):
        """
        Return all training jobs.
        """

        return (
            db.query(TrainingJob)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        job_id: int
    ):
        """
        Retrieve training job by id.
        """

        return (
            db.query(TrainingJob)
            .filter(
                TrainingJob.id == job_id
            )
            .first()
        )

    def create(
        self,
        db: Session,
        job: TrainingJob
    ):
        """
        Persist training job.
        """

        db.add(job)

        db.commit()

        db.refresh(job)

        return job

    def update(
        self,
        db: Session,
        job: TrainingJob
    ):
        """
        Persist changes.
        """

        db.commit()

        db.refresh(job)

        return job