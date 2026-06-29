"""
Frame Image Repository
"""

from sqlalchemy.orm import Session

from models.frame_image import FrameImage

from models.frame_extraction_job import FrameExtractionJob
from models.video import Video

class FrameImageRepository:

    def get_all( self, db: Session ):
        return (
            db.query(FrameImage)
            .all()
        )

    def get_by_job( self, db: Session, job_id: int ):
        return (
            db.query(FrameImage)
            .filter(
                FrameImage.frameextractionjobid == job_id
            )
            .all()
        )

    def create( self, db: Session, image: FrameImage ):
        db.add(image)

        db.commit()

        db.refresh(image)

        return image

    def create_many( self, db: Session, images: list[FrameImage] ):
        db.add_all(images)

        db.commit()

    
    def get_by_id( self, db, frame_id: int ):
        return (
            db.query(FrameImage)
            .filter(
                FrameImage.id == frame_id
            )
            .first()
    )


    """ Get all frame images that belongs to a dataset version """
    def get_by_dataset_version(self,db:Session,dataset_version_id:int):
        """ FrameImage
                 -> FrameExtractionJob
                 -> Video
                 -> DatasetVersion
         """
        return(db.query(FrameImage).join(FrameExtractionJob,FrameImage.frameextractionjobid==FrameExtractionJob.id).
               join(Video,FrameExtractionJob.videoid==Video.id).filter(Video.datasetversionid==dataset_version_id).all())




