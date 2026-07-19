# EthicEye
# Operations Manual

Version: 1.0

Document Type:
Operations & Administration Manual

Status:
Draft

Technology Stack

Windows 11 / Linux (Ubuntu LTS)

Python 3.13+

FastAPI

PHP 8.3+

PostgreSQL 17+

pgvector

SQLAlchemy

Alembic

OpenCV

PyTorch

YOLO

Uvicorn

Nginx (Production)

---

# Table of Contents

1. Purpose
2. Intended Audience
3. Operational Philosophy
4. System Requirements
5. Software Requirements
6. Installation Guide
7. Environment Configuration
8. Database Setup
9. Backend Deployment
10. Frontend Deployment
11. AI Environment
12. Storage Structure
13. Startup Procedure
14. Shutdown Procedure
15. Daily Operations
16. Monitoring
17. Backup Strategy
18. Restore Procedure
19. Disaster Recovery
20. User Administration
21. Model Administration
22. Dataset Administration
23. Runtime Administration
24. Logging
25. Troubleshooting
26. Maintenance Schedule
27. Upgrade Procedure
28. Security Checklist
29. Operational Checklists
30. Summary

---

# 1. Purpose

This manual defines the operational
procedures required to install,
configure,
operate,
monitor,
maintain,
and recover the EthicEye platform.

---

# 2. Intended Audience

System Administrators

Developers

DevOps Engineers

Database Administrators

AI Engineers

Operations Team

Reviewers

---

# 3. Operational Philosophy

Operate predictably.

Automate repetitive work.

Preserve evidence.

Monitor continuously.

Recover safely.

Document every change.

---

# 4. System Requirements

Minimum (Development)

CPU
Intel Core i5 / Ryzen 5

RAM
16 GB

GPU
NVIDIA RTX 3060 (8 GB)

Storage
500 GB SSD

Recommended (Development)

CPU
Intel Core 7 / Ryzen 7

RAM
32 GB

GPU
RTX 4060 / RTX 5060 or better

Storage
1 TB NVMe SSD

Production (Scalable)

64 GB+ RAM

Dedicated GPU

RAID Storage

UPS Power Backup

---

# 5. Software Requirements

Python 3.13+

PHP 8.3+

Composer

Node.js (optional asset compilation)

PostgreSQL 17+

pgvector

Git

CUDA Toolkit

NVIDIA Driver

FFmpeg

---

# 6. Installation Guide

Step 1

Clone repository

Step 2

Create Python virtual environment

Step 3

Install backend dependencies

Step 4

Install PHP dependencies

Step 5

Configure environment variables

Step 6

Create PostgreSQL database

Step 7

Enable pgvector

Step 8

Run Alembic migrations

Step 9

Seed reference data

Step 10

Create administrator account

Step 11

Verify installation

---

# 7. Environment Configuration

Environment Variables

DATABASE_URL

JWT_SECRET

JWT_EXPIRATION

MODEL_STORAGE_PATH

VIDEO_STORAGE_PATH

FRAME_STORAGE_PATH

EXPORT_PATH

LOG_PATH

UPLOAD_LIMIT

GPU_DEVICE

DEFAULT_MODEL

---

# 8. Database Setup

Create PostgreSQL database

Install pgvector extension

Create application user

Assign privileges

Run migrations

Insert reference data

Verify schema integrity

Schedule automatic backups

---

# 9. Backend Deployment

Create virtual environment

Install requirements

Run Alembic migration

Validate configuration

Start FastAPI

Verify API health endpoint

Enable structured logging

---

# 10. Frontend Deployment

Configure PHP environment

Set API endpoint

Configure JWT settings

Deploy assets

Validate routing

Test authentication

---

# 11. AI Environment

Verify GPU

Load inference models

Validate CUDA

Check available memory

Run inference smoke test

Load embeddings

Validate capability registry

---

# 12. Storage Structure

storage/

├── videos/
├── frames/
├── datasets/
├── exports/
├── models/
├── checkpoints/
├── reports/
├── logs/
├── cache/
└── temporary/

Only metadata resides in PostgreSQL.

Large files remain on disk.

---

# 13. Startup Procedure

Power system

↓

Verify database

↓

Verify storage

↓

Start PostgreSQL

↓

Start FastAPI

↓

Start PHP frontend

↓

Initialize AI models

↓

Initialize WebSocket

↓

Verify runtime

↓

System Ready

---

# 14. Shutdown Procedure

Stop active training

Flush queues

Close WebSockets

Stop FastAPI

Stop PHP

Stop PostgreSQL

Archive logs

Verify backups

Shutdown server

---

# 15. Daily Operations

Verify system health

Check GPU utilization

Check runtime queue

Review alerts

Review incidents

Review storage capacity

Review failed jobs

Review backup status

Verify camera connectivity

---

# 16. Monitoring

Monitor

API availability

CPU

GPU

Memory

Disk

Network

Database

Inference latency

Camera health

Queue length

Knowledge growth

Training jobs

Deployment status

---

# 17. Backup Strategy

Daily

Incremental backup

Weekly

Full backup

Monthly

Archive

Back up

Database

Configuration

Models

Datasets

Knowledge graph

Reports

Logs

---

# 18. Restore Procedure

Restore database

Restore storage

Restore models

Restore configuration

Restore knowledge

Validate integrity

Restart services

Run health checks

---

# 19. Disaster Recovery

Failure Types

Database corruption

Disk failure

GPU failure

Power outage

Network outage

Application crash

Recovery Goals

Restore services

Preserve evidence

Recover latest backup

Validate system integrity

Resume operations

---

# 20. User Administration

Create users

Assign roles

Reset passwords

Disable accounts

Review permissions

Audit user activity

---

# 21. Model Administration

Register model

Approve model

Deprecate model

Deploy model

Rollback model

Archive model

Review metrics

---

# 22. Dataset Administration

Import

Validate

Version

Export

Archive

Delete (logical only)

Review lineage

---

# 23. Runtime Administration

Monitor cameras

Restart runtime workers

Restart AI engine

Reload models

Monitor queues

View runtime logs

---

# 24. Logging

Application logs

API logs

Training logs

Deployment logs

Audit logs

Security logs

Runtime logs

Knowledge logs

All logs include

Timestamp

Request ID

User

Severity

Module

Message

---

# 25. Troubleshooting

Issue

API unavailable

Check

FastAPI status

Database

Firewall

Configuration

Issue

No camera stream

Check

RTSP

Network

Camera power

Credentials

Issue

GPU unavailable

Check

Driver

CUDA

PyTorch

NVIDIA-SMI

Issue

Training failed

Check

Dataset

Disk

GPU memory

Logs

Issue

Slow inference

Check

GPU utilization

Model size

Queue

Runtime logs

---

# 26. Maintenance Schedule

Daily

Health review

Weekly

Database maintenance

Storage cleanup

Monthly

Security review

Performance review

Quarterly

Model evaluation

Dataset review

Annual

Disaster recovery drill

Architecture review

Dependency audit

---

# 27. Upgrade Procedure

Backup system

Backup database

Export configuration

Update dependencies

Run migrations

Validate models

Run smoke tests

Restart services

Monitor runtime

Approve release

---

# 28. Security Checklist

HTTPS enabled

JWT valid

Secrets rotated

Database secured

Unused accounts disabled

Audit logs active

Backups encrypted

Least privilege enforced

---

# 29. Operational Checklists

Daily

□ API healthy

□ Database healthy

□ Cameras online

□ GPU available

□ Queue empty

□ Backup successful

□ Storage available

Weekly

□ Review logs

□ Review incidents

□ Validate backups

□ Security review

Monthly

□ Dependency updates

□ Model review

□ Dataset review

□ Storage cleanup

□ Restore test

---

# 30. Summary

The EthicEye Operations Manual provides
the operational procedures required
to deploy,
operate,
maintain,
secure,
monitor,
and recover the platform.

It ensures that every installation
follows consistent operational standards,
supports reproducible deployments,
protects organizational knowledge,
and enables long-term maintainability
of the Cognitive Surveillance Intelligence Platform.