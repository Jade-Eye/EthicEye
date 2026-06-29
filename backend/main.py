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

from api.yolo_exports.routes import ( router as yolo_export_router ) # for saved data in yolo format

from api.training_jobs import ( router as training_job_router ) # for yolo training phase

from fastapi.staticfiles import StaticFiles # accessing physical file

from fastapi.middleware.cors import CORSMiddleware

from api.dashboard import ( router as dashboard_router ) # Dashboard data loader


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)
# ---------------------------------------------------------
# CORS Configuration
#
# Allows React frontend to access FastAPI backend.
# ---------------------------------------------------------

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]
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
app.include_router(yolo_export_router)
app.include_router(training_job_router)
app.include_router(dashboard_router)
app.mount("/storage",StaticFiles(directory="../storage"),name="storage")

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