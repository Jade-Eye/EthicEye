"""
Label Class Repository
"""

from sqlalchemy.orm import Session

from models.label_class import LabelClass


class LabelClassRepository:

    def get_all(
        self,
        db: Session
    ):
        return (
            db.query(LabelClass)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        label_id: int
    ):
        return (
            db.query(LabelClass)
            .filter(
                LabelClass.id == label_id
            )
            .first()
        )

    def get_by_category(
        self,
        db: Session,
        category_id: int
    ):
        return (
            db.query(LabelClass)
            .filter(
                LabelClass.categoryid == category_id
            )
            .all()
        )

    def create(
        self,
        db: Session,
        label_class: LabelClass
    ):
        db.add(label_class)

        db.commit()

        db.refresh(label_class)

        return label_class
    
    def update(self,db:Session,label:LabelClass):
        db.commit()
        db.refresh(label)
        return label
