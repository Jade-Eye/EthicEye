"""
Frame Annotation Schemas
"""

from pydantic import BaseModel
from pydantic import ConfigDict


class FrameAnnotationCreate(BaseModel):

    frameimageid: int

    labelclassid: int

    bbox_xmin: int
    bbox_ymin: int

    bbox_xmax: int
    bbox_ymax: int


class FrameAnnotationResponse(BaseModel):

    model_config = ConfigDict(
        from_attributes=True
    )

    id: int

    frameimageid: int

    labelclassid: int

    bbox_xmin: int
    bbox_ymin: int

    bbox_xmax: int
    bbox_ymax: int