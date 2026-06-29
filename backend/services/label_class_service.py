"""
Label Class Service
"""

from fastapi import HTTPException

from models.label_class import LabelClass

from repositories.category_repository import (
    CategoryRepository
)

from repositories.label_class_repository import (
    LabelClassRepository
)


class LabelClassService:

    def __init__(self):

        self.category_repository = (
            CategoryRepository()
        )

        self.repository = (
            LabelClassRepository()
        )

    def get_labels(
        self,
        db
    ):
        return self.repository.get_all(db)

    def get_labels_by_category(
        self,
        db,
        category_id: int
    ):
        return self.repository.get_by_category(
            db,
            category_id
        )

    def create_label(
        self,
        db,
        request
    ):
        category = (
            self.category_repository
            .get_by_id(
                db,
                request.categoryid
            )
        )

        if category is None:
            raise HTTPException(
                status_code=404,
                detail="Category not found"
            )

        label = LabelClass(
            categoryid=request.categoryid,
            name=request.name,
            description=request.description,
            labeltype=request.labeltype,
            color=request.color
        )

        return self.repository.create(
            db,
            label
        )
    
    def update_label(self,db,label_id:int,request):
        label=(self.repository.get_by_id(db,label_id))
        if label is None:
            raise HTTPException(status_code=404,detail="Label not found")
        label.description=(request.description)
        label.labeltype=(request.labeltype)
        label.color=(request.color)
        label.status=(request.status)

        return(self.repository.update(db,label))