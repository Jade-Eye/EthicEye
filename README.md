# EthicEye

EthicEye is a web application for preparing video data for object-detection workflows. It connects a React interface to a FastAPI backend for managing datasets, extracting video frames, annotating frames with bounding boxes, and exporting annotations in YOLO format.

## Overview

The current implementation focuses on the data preparation and annotation workflow. Users can organize videos into dataset versions, extract frames, assign label classes, draw bounding boxes, and export the resulting images and labels for use in a YOLO-compatible dataset.

## Features

- Dashboard with counts for categories, datasets, dataset versions, videos, frames, annotations, and training jobs.
- Backend endpoints for managing categories, datasets, dataset versions, videos, labels, frames, and annotations.
- Video upload and frame extraction using OpenCV.
- Frame extraction jobs with duplicate-frame removal.
- Annotation Studio for selecting a frame and label class, drawing bounding boxes, and saving annotations.
- YOLO-format export that writes images, label files, and a `data.yaml` file.
- Training-job record creation and listing.

## Architecture and workflow

The React frontend calls the FastAPI backend through an Axios client. The backend organizes API routes, services, repositories, schemas, and SQLAlchemy models, and connects to PostgreSQL.

The implemented data-preparation flow is:

1. Organize videos under a dataset version.
2. Create and execute a frame-extraction job.
3. Review extracted frames and define label classes.
4. Draw and save bounding-box annotations in the Annotation Studio.
5. Export a dataset version to YOLO format.

The training-job endpoints currently create and list job records; they do not start model training.

## Tech stack

- **Frontend:** React, TypeScript, Vite, React Router, Axios, React Konva, Konva
- **Backend:** Python, FastAPI, SQLAlchemy, Pydantic
- **Database:** PostgreSQL, with Alembic configuration
- **Image and ML dependencies:** OpenCV, PyTorch, Torchvision, Ultralytics

## Setup

### Prerequisites

- Node.js and npm
- Python
- PostgreSQL
- A PostgreSQL database whose schema matches the backend models

The backend reads required settings from `backend/.env`. The checked-in `backend/.env.example` is empty, so create `backend/.env` and provide values for:

```text
APP_NAME=
APP_VERSION=
DEBUG=

POSTGRES_SERVER=
POSTGRES_PORT=
POSTGRES_DB=
POSTGRES_USER=
POSTGRES_PASSWORD=

DATASET_STORAGE_PATH=
MODEL_STORAGE_PATH=
VIDEO_STORAGE_PATH=
```

The repository contains SQL files under `database/schema/`, but it does not currently provide a verified one-command database bootstrap or populated Alembic migration versions. Review the schema files before applying them to a database.

### Start the backend

From the repository root:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8001
```

On macOS or Linux, activate the virtual environment with:

```bash
source .venv/bin/activate
```

The API’s interactive documentation is available at `http://127.0.0.1:8001/docs`.

### Start the frontend

In a second terminal:

```bash
cd app
npm install
npm run dev
```

Open the local address printed by Vite. The frontend API client is configured for `http://127.0.0.1:8001`.

## Usage

1. Start PostgreSQL, the backend, and the frontend.
2. Create or select dataset and dataset-version records through the application’s available pages or backend API.
3. Add a video to a dataset version and run a frame-extraction job.
4. Open the frame and annotation views to select labels and draw bounding boxes.
5. Request a YOLO export for the dataset version. Exported files are written under `storage/yolo_exports/`.

The backend exposes additional routes, including dataset, video, frame-extraction, annotation, dashboard, training-job, and YOLO-export endpoints. See the route modules under `backend/api/`.

## Project structure

```text
.
├── app/                  # React, TypeScript, and Vite frontend
│   └── src/
│       ├── components/   # Shared UI and bounding-box canvas
│       ├── layouts/      # Main application layout
│       ├── pages/        # Dashboard, frame browser, annotation studio
│       ├── services/     # Frontend API clients
│       └── types/        # TypeScript data types
├── backend/              # FastAPI application
│   ├── api/              # API route modules
│   ├── core/             # Settings and shared backend configuration
│   ├── database/         # SQLAlchemy database connection and base
│   ├── models/           # SQLAlchemy models
│   ├── repositories/     # Database access
│   ├── schemas/          # API request and response schemas
│   └── services/         # Application and data-processing logic
├── database/schema/      # SQL schema and index files
├── docs/                 # Architecture and project documentation
├── scripts/              # Dataset and frame utility scripts
└── storage/              # Video, extracted-frame, and export files
```

## Results and limitations

The repository includes example video, extracted-frame, and YOLO-export files. It does not publish verified model-training results or benchmark metrics, so no accuracy or performance figures are reported here.

The current frontend routes are limited to the dashboard, frame browser, and Annotation Studio. Although PyTorch, Torchvision, and Ultralytics appear in the backend requirements, the implemented training-job routes only create and list records; an executed training pipeline is not present in those routes. The root `compose.yaml` defines the frontend service only and does not provision the backend or PostgreSQL database.
