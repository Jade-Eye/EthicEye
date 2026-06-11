-- Index Strategy
CREATE INDEX IX_Category_Name
ON Category(Name);

SELECT *
FROM Dataset
WHERE CategoryId = ?;

CREATE INDEX IX_Dataset_CategoryId
ON Dataset(CategoryId);

SELECT *
FROM DatasetVersion
WHERE DatasetId = ?
ORDER BY VersionNumber DESC;

CREATE INDEX IX_DatasetVersion_DatasetId
ON DatasetVersion(DatasetId);

CREATE INDEX IX_DatasetVersion_VersionNumber
ON DatasetVersion(VersionNumber);

CREATE INDEX IX_Video_DatasetVersionId
ON Video(DatasetVersionId);

CREATE INDEX IX_FrameExtractionJob_VideoId
ON FrameExtractionJob(VideoId);

CREATE INDEX IX_FrameExtractionJob_Status
ON FrameExtractionJob(Status);

CREATE INDEX IX_TrainingJob_DatasetVersionId
ON TrainingJob(DatasetVersionId);

CREATE INDEX IX_TrainingJob_Status
ON TrainingJob(Status);

CREATE INDEX IX_TrainingJob_DatasetVersionId
ON TrainingJob(DatasetVersionId);

CREATE INDEX IX_TrainingJob_Status
ON TrainingJob(Status);

CREATE INDEX IX_TrainingMetric_TrainingJobId
ON TrainingMetric(TrainingJobId);

CREATE INDEX IX_ModelVersion_TrainingJobId
ON ModelVersion(TrainingJobId);

CREATE INDEX IX_ModelVersion_Status
ON ModelVersion(Status);

CREATE INDEX IX_InferenceTest_ModelVersionId
ON InferenceTest(ModelVersionId);


ALTER TABLE frameextractionjob
ADD COLUMN updatedat TIMESTAMP DEFAULT CURRENT_TIMESTAMP;

CREATE INDEX ix_labelclass_categoryid
ON labelclass(categoryid);

CREATE INDEX ix_frameimage_job
ON frameimage(frameextractionjobid);

CREATE INDEX ix_frameimage_status
ON frameimage(annotationstatus);


CREATE INDEX ix_frameannotation_frameimageid
ON frameannotation(frameimageid);

CREATE INDEX ix_frameannotation_labelclassid
ON frameannotation(labelclassid);