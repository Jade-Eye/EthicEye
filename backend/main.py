"""
EthicEye Main Application Entry Point.
"""

from fastapi import FastAPI

from core.config import settings

from api.categories.routes import router as category_router # For Anaomaly detection categories

from api.datasets.routes import router as dataset_router # for datasets, which are collections of data that can be used for training and evaluation of anomaly detection models. 

from api.datasetversions.routes import router as datasetversion_router # for dataset versions, which are specific versions of datasets that can be used for training and evaluation of anomaly detection models.

from api.videos.routes import router as video_router # for videos, which are individual video files that can be used for training and evaluation of anomaly detection models.

from api.frame_extraction_jobs.routes import router as frame_extraction_job_router # for frame extraction jobs, which are used to extract frames from videos for training and evaluation of anomaly detection models.

from api.label_classes.routes import  router as label_class_router  # for creating labels for training model with labelled datasets

from api.frame_images.routes import  router as frame_image_router # for creating frame labelling 

from api.frame_annotations import  router as frame_annotation_router # for frame labeling in application

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)
#----------------------------------------------------------------
# Include API routers
#----------------------------------------------------------------
app.include_router(category_router)
app.include_router(dataset_router)
app.include_router(datasetversion_router)
app.include_router(video_router)
app.include_router(frame_extraction_job_router)
app.include_router(label_class_router)
app.include_router(frame_image_router)
app.include_router(frame_annotation_router)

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