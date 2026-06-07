from repositories.category_repository import CategoryRepository
from models.category import Category


class CategoryService:

    def __init__(self):
        self.repository = CategoryRepository()

    def get_categories(
        self,
        db
    ):
        return self.repository.get_all(db)

    def create_category(
        self,
        db,
        request
    ):
        category = Category(
            name=request.name,
            description=request.description
        )

        return self.repository.create(
            db,
            category
        )