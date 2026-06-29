"""
Training Job Schemas

Defines request and response
contracts for Training Job APIs.
"""

from pydantic import BaseModel


class TrainingJobCreate(BaseModel):
    """
    Create Training Job Request
    """

    datasetversionid: int

    modelname: str

    modeltype: str

    epochs: int

    batchsize: int

    imagewidth: int

    imageheight: int


class TrainingJobResponse(BaseModel):
    """
    Training Job Response
    """

    id: int

    datasetversionid: int

    modelname: str

    modeltype: str

    epochs: int

    batchsize: int

    imagewidth: int

    imageheight: int

    status: str

    class Config:
        from_attributes = True