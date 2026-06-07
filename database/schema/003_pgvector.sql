CREATE EXTENSION IF NOT EXISTS vector;

-- Future table
CREATE TABLE Embedding
(
    Id BIGSERIAL PRIMARY KEY,

    SourceType VARCHAR(50),

    SourceId BIGINT,

    Embedding VECTOR(768),

    CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

