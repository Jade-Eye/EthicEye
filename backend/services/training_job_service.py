"""
Training Job Service

Business logic layer for
Training Job operations.
"""

from fastapi import HTTPException

from models.training_job import (
    TrainingJob
)

from repositories.training_job_repository import (
    TrainingJobRepository
)

from repositories.dataset_version_repository import (
    DatasetVersionRepository
)


class TrainingJobService:

    def __init__(self):

        self.repository = (
            TrainingJobRepository()
        )

        self.dataset_version_repository = (
            DatasetVersionRepository()
        )

    def get_jobs(
        self,
        db
    ):
        """
        Return all training jobs.
        """

        return self.repository.get_all(
            db
        )

    def create_job(
        self,
        db,
        request
    ):
        """
        Create training job.

        Validation
        ----------
        1. Dataset version exists
        2. Epochs > 0
        3. Batch size > 0
        """

        dataset_version = (
            self.dataset_version_repository
            .get_by_id(
                db,
                request.datasetversionid
            )
        )

        if dataset_version is None:

            raise HTTPException(
                status_code=404,
                detail="Dataset version not found"
            )

        if request.epochs <= 0:

            raise HTTPException(
                status_code=400,
                detail="Epochs must be greater than zero"
            )

        if request.batchsize <= 0:

            raise HTTPException(
                status_code=400,
                detail="Batch size must be greater than zero"
            )

        job = TrainingJob(
            datasetversionid=request.datasetversionid,
            modelname=request.modelname,
            modeltype=request.modeltype,
            epochs=request.epochs,
            batchsize=request.batchsize,
            imagewidth=request.imagewidth,
            imageheight=request.imageheight
        )

        return self.repository.create(
            db,
            job
        )