"""
EthicEye Main Application Entry Point.
"""

from fastapi import FastAPI

from core.config import settings

from api.categories.routes import router as category_router

from api.datasets.routes import router as dataset_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)

app.include_router(category_router)
app.include_router(dataset_router)

@app.get("/")
def root():
    """
    Health endpoint.
    """

    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running"
    }



from models.category import Category

@app.get("/debug/category")
def debug_category():
    return {
        "table": Category.__tablename__,
        "columns": list(Category.__table__.columns.keys())
    }