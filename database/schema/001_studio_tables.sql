--  Detection categories

CREATE TABLE Category
(
    Id BIGSERIAL PRIMARY KEY,

    Name VARCHAR(100) NOT NULL UNIQUE,

    Description TEXT,

    Status VARCHAR(50) NOT NULL DEFAULT 'Active',

    CreatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    UpdatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);


-- Represents logical dataset
CREATE TABLE Dataset
(
    Id BIGSERIAL PRIMARY KEY,

    CategoryId BIGINT NOT NULL,

    Name VARCHAR(200) NOT NULL,

    Description TEXT,

    Status VARCHAR(50) NOT NULL DEFAULT 'Active',

    CreatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    UpdatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT FK_Dataset_Category
        FOREIGN KEY (CategoryId)
        REFERENCES Category(Id)
);

--  Dataset V1 Dataset V2 Dataset V3
CREATE TABLE DatasetVersion
(
    Id BIGSERIAL PRIMARY KEY,

    DatasetId BIGINT NOT NULL,

    VersionNumber INTEGER NOT NULL,

    TrainImageCount INTEGER DEFAULT 0,

    ValidationImageCount INTEGER DEFAULT 0,

    TestImageCount INTEGER DEFAULT 0,

    LabelCount INTEGER DEFAULT 0,

    Notes TEXT,

    Status VARCHAR(50) DEFAULT 'Draft',

    CreatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    UpdatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT FK_DatasetVersion_Dataset
        FOREIGN KEY (DatasetId)
        REFERENCES Dataset(Id)
);


-- Uploaded source videos
CREATE TABLE Video
(
    Id BIGSERIAL PRIMARY KEY,

    DatasetVersionId BIGINT NOT NULL,

    FileName VARCHAR(255) NOT NULL,

    FilePath TEXT NOT NULL,

    DurationSeconds INTEGER,

    FPS NUMERIC(10,2),

    Width INTEGER,

    Height INTEGER,

    FileSizeMB NUMERIC(10,2),

    Status VARCHAR(50) DEFAULT 'Uploaded',

    CreatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    UpdatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT FK_Video_DatasetVersion
        FOREIGN KEY (DatasetVersionId)
        REFERENCES DatasetVersion(Id)
);


-- Track extraction operations
CREATE TABLE FrameExtractionJob
(
    Id BIGSERIAL PRIMARY KEY,

    VideoId BIGINT NOT NULL,

    ExtractionFPS NUMERIC(10,2),

    TotalFramesExtracted INTEGER,

    DuplicateFramesRemoved INTEGER,

    RemainingFrames INTEGER,

    Status VARCHAR(50) DEFAULT 'Pending',

    StartedAt TIMESTAMP,

    CompletedAt TIMESTAMP,

    CreatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT FK_FrameExtractionJob_Video
        FOREIGN KEY (VideoId)
        REFERENCES Video(Id)
);

-- YOLO training execution
CREATE TABLE TrainingJob
(
    Id BIGSERIAL PRIMARY KEY,

    DatasetVersionId BIGINT NOT NULL,

    ModelName VARCHAR(100),

    Epochs INTEGER,

    BatchSize INTEGER,

    ImageSize INTEGER,

    Device VARCHAR(50),

    Status VARCHAR(50) DEFAULT 'Pending',

    StartedAt TIMESTAMP,

    CompletedAt TIMESTAMP,

    CreatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT FK_TrainingJob_DatasetVersion
        FOREIGN KEY (DatasetVersionId)
        REFERENCES DatasetVersion(Id)
);

-- Store training results
CREATE TABLE TrainingMetric
(
    Id BIGSERIAL PRIMARY KEY,

    TrainingJobId BIGINT NOT NULL,

    Precision NUMERIC(10,4),

    Recall NUMERIC(10,4),

    Map50 NUMERIC(10,4),

    Map5095 NUMERIC(10,4),

    Fitness NUMERIC(10,4),

    FinalLoss NUMERIC(10,4),

    CreatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT FK_TrainingMetric_TrainingJob
        FOREIGN KEY (TrainingJobId)
        REFERENCES TrainingJob(Id)
);

-- Store trained model metadata
CREATE TABLE ModelVersion
(
    Id BIGSERIAL PRIMARY KEY,

    TrainingJobId BIGINT NOT NULL,

    VersionName VARCHAR(100),

    WeightFilePath TEXT,

    BestModel BOOLEAN DEFAULT TRUE,

    Accuracy NUMERIC(10,4),

    Status VARCHAR(50) DEFAULT 'Ready',

    CreatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT FK_ModelVersion_TrainingJob
        FOREIGN KEY (TrainingJobId)
        REFERENCES TrainingJob(Id)
);

-- Testing uploaded images/videos
CREATE TABLE InferenceTest
(
    Id BIGSERIAL PRIMARY KEY,

    ModelVersionId BIGINT NOT NULL,

    FileName VARCHAR(255),

    FilePath TEXT,

    DetectionCount INTEGER,

    ProcessingTimeMS INTEGER,

    ResultJson JSONB,

    CreatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT FK_InferenceTest_ModelVersion
        FOREIGN KEY (ModelVersionId)
        REFERENCES ModelVersion(Id)
);

-- pg vectors
CREATE EXTENSION IF NOT EXISTS vector;

-- embeddings for dataset version
CREATE TABLE Embedding
(
    Id BIGSERIAL PRIMARY KEY,

    SourceType VARCHAR(50),

    SourceId BIGINT,

    Embedding VECTOR(768)
);

-- 
CREATE TABLE IF NOT EXISTS Category
(
    Id BIGSERIAL PRIMARY KEY,

    Name VARCHAR(100) NOT NULL UNIQUE,

    Description TEXT,

    Status VARCHAR(50) NOT NULL DEFAULT 'Active',

    CreatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    UpdatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Label class categories
CREATE TABLE labelclass
(
    id BIGSERIAL PRIMARY KEY,

    categoryid BIGINT NOT NULL,

    name VARCHAR(100) NOT NULL,

    description TEXT,

    labeltype VARCHAR(50) NOT NULL,

    status VARCHAR(50) DEFAULT 'Active',

    createdat TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updatedat TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_labelclass_category
        FOREIGN KEY(categoryid)
        REFERENCES category(id)
);

CREATE TABLE frameimage
(
    id BIGSERIAL PRIMARY KEY,

    frameextractionjobid BIGINT NOT NULL,

    filename VARCHAR(255) NOT NULL,

    filepath TEXT NOT NULL,

    width INTEGER,

    height INTEGER,

    annotationstatus VARCHAR(50)
        DEFAULT 'Pending',

    createdat TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP,

    updatedat TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_frameimage_job
        FOREIGN KEY(frameextractionjobid)
        REFERENCES frameextractionjob(id)
);


CREATE TABLE frameannotation
(
    id BIGSERIAL PRIMARY KEY,

    frameimageid BIGINT NOT NULL,
    labelclassid BIGINT NOT NULL,

    bbox_xmin INTEGER NOT NULL,
    bbox_ymin INTEGER NOT NULL,

    bbox_xmax INTEGER NOT NULL,
    bbox_ymax INTEGER NOT NULL,

    createdat TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updatedat TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_frameannotation_frame
        FOREIGN KEY(frameimageid)
        REFERENCES frameimage(id),

    CONSTRAINT fk_frameannotation_label
        FOREIGN KEY(labelclassid)
        REFERENCES labelclass(id)
);

CREATE TABLE frameannotation
(
    id BIGSERIAL PRIMARY KEY,

    frameimageid BIGINT NOT NULL,
    labelclassid BIGINT NOT NULL,

    x1 INTEGER NOT NULL,
    y1 INTEGER NOT NULL,

    x2 INTEGER NOT NULL,
    y2 INTEGER NOT NULL,

    createdat TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updatedat TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_frameannotation_frame
        FOREIGN KEY(frameimageid)
        REFERENCES frameimage(id),

    CONSTRAINT fk_frameannotation_label
        FOREIGN KEY(labelclassid)
        REFERENCES labelclass(id)
);




CREATE TABLE trainingjob
(
    id BIGSERIAL PRIMARY KEY,

    datasetversionid BIGINT NOT NULL,

    modelname VARCHAR(255) NOT NULL,

    modeltype VARCHAR(100) NOT NULL,

    epochs INTEGER NOT NULL,

    batchsize INTEGER NOT NULL,

    imagewidth INTEGER NOT NULL,

    imageheight INTEGER NOT NULL,

    status VARCHAR(50) NOT NULL DEFAULT 'Pending',

    trainingstartedat TIMESTAMP NULL,

    trainingcompletedat TIMESTAMP NULL,

    createdat TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    updatedat TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_trainingjob_datasetversion
        FOREIGN KEY(datasetversionid)
        REFERENCES datasetversion(id)
);