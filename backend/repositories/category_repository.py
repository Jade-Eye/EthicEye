from sqlalchemy.orm import Session

from models.category import Category


class CategoryRepository:

    def get_all(
        self,
        db: Session
    ):
        return db.query(Category).all()

    def get_by_id(
        self,
        db: Session,
        category_id: int
    ):
        return (
            db.query(Category)
            .filter(Category.id == category_id)
            .first()
        )

    def create(
        self,
        db: Session,
        category: Category
    ):
        db.add(category)
        db.commit()
        db.refresh(category)

        return category