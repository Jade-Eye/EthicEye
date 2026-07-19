# EthicEye
# Database Schema

Version: 1.0

Document Type:
Database Design Specification

Status:
Draft

Database:
PostgreSQL 17+

Extensions:
pgvector
uuid-ossp
pgcrypto

---

# Table of Contents

1. Purpose
2. Database Design Principles
3. Database Overview
4. Schema Organization
5. Core Tables
6. Authentication Schema
7. Surveillance Schema
8. Intelligence Schema
9. Dataset Schema
10. Training Schema
11. Deployment Schema
12. Knowledge Schema
13. System Schema
14. Relationships
15. Indexing Strategy
16. Vector Storage
17. Constraints
18. Audit Strategy
19. Backup Strategy
20. Summary

---

# 1. Purpose

This document defines the relational database
used by the EthicEye platform.

The database serves as the persistent memory
for surveillance operations,
Artificial Intelligence,
knowledge management,
training,
and platform governance.

---

# 2. Database Design Principles

Normalize transactional data.

Denormalize only for performance.

Use UUID primary keys.

Soft delete operational records.

Immutable historical records.

Version important assets.

Audit every critical operation.

Use pgvector for semantic search.

Maintain referential integrity.

---

# 3. Database Overview

Database

EthicEye

Schemas

auth

surveillance

intelligence

dataset

training

deployment

knowledge

system

Keeping domains separate improves
security,
maintenance,
and scalability.

---

# 4. Schema Organization

auth

Users

Roles

Permissions

Sessions

-------------------------

surveillance

Cameras

Videos

Frames

Observations

Tracks

Alerts

Incidents

-------------------------

intelligence

Events

Recommendations

Evidence

Reasoning

Unknown Events

-------------------------

dataset

Datasets

Dataset Versions

Annotations

Reviews

Exports

-------------------------

training

Experiments

Training Jobs

Metrics

Models

Benchmarks

-------------------------

deployment

Deployments

Runtime Policies

Assignments

Rollback History

-------------------------

knowledge

Knowledge Graph

Relationships

Embeddings

Similarity

-------------------------

system

Settings

Audit Logs

Notifications

Health

Configurations

---

# 5. Core Tables

Every table includes

id UUID

created_at

updated_at

created_by

updated_by

status

version

is_deleted

deleted_at

These provide consistent governance.

---

# 6. Authentication Schema

Tables

users

roles

permissions

role_permissions

user_roles

sessions

refresh_tokens

api_keys

login_history

password_history

Relationships

User

↓

Roles

↓

Permissions

---

# 7. Surveillance Schema

Tables

cameras

camera_groups

camera_locations

videos

frames

observations

object_tracks

alerts

incidents

incident_evidence

camera_health

Example

Camera

↓

Video

↓

Frame

↓

Observation

↓

Track

↓

Event

↓

Incident

---

# 8. Intelligence Schema

Tables

events

event_timelines

reasoning_steps

recommendations

evidence

unknown_events

behavior_patterns

similarity_results

confidence_scores

policy_decisions

---

# 9. Dataset Schema

Tables

categories

datasets

dataset_versions

dataset_videos

dataset_frames

annotations

annotation_reviews

annotation_versions

dataset_exports

validation_reports

quality_reports

---

# 10. Training Schema

Tables

training_jobs

training_configs

experiments

hyperparameters

evaluation_reports

benchmarks

models

model_versions

training_metrics

validation_metrics

---

# 11. Deployment Schema

Tables

deployments

deployment_packages

deployment_assignments

deployment_history

rollback_history

runtime_policies

health_reports

drift_reports

---

# 12. Knowledge Schema

Tables

knowledge_entities

knowledge_relationships

knowledge_versions

embeddings

similarity_cache

reasoning_history

graph_snapshots

knowledge_metrics

---

# 13. System Schema

Tables

audit_logs

notifications

system_settings

health_checks

background_jobs

error_logs

feature_flags

configuration_history

---

# 14. Relationships

User

↓

Dataset

↓

Dataset Version

↓

Annotations

↓

Training Job

↓

Model

↓

Deployment

↓

Runtime

↓

Knowledge

↓

Future Learning

Another relationship

Camera

↓

Video

↓

Frame

↓

Observation

↓

Event

↓

Incident

↓

Evidence

↓

Knowledge Entity

---

# 15. Indexing Strategy

Index

UUID Primary Keys

Foreign Keys

Camera Timestamp

Frame Timestamp

Incident Timestamp

Event Confidence

Training Status

Deployment Status

Knowledge Entity Type

Annotation Category

Composite indexes

(camera_id, timestamp)

(dataset_version_id, category)

(model_id, deployment_status)

---

# 16. Vector Storage

Use PostgreSQL pgvector.

Embedding tables

Frame Embeddings

Observation Embeddings

Event Embeddings

Incident Embeddings

Annotation Embeddings

Knowledge Embeddings

Model Embeddings

Example dimension

VECTOR(768)

Future dimensions remain configurable.

---

# 17. Constraints

Enforce

Primary Keys

Foreign Keys

Unique Constraints

Check Constraints

Cascade Rules

Immutable Versions

Valid Status Values

Non-null Critical Fields

Database integrity is mandatory.

---

# 18. Audit Strategy

Audit

Authentication

Dataset Changes

Annotations

Training

Deployments

Knowledge Updates

Configuration

Security Events

Audit records are immutable.

---

# 19. Backup Strategy

Back up

Entire Database

Knowledge Graph

pgvector Indexes

Configurations

Audit Logs

Daily Incremental

Weekly Full

Monthly Archive

Backups verified through restore testing.

---

# 20. Summary

The EthicEye database provides

Transactional integrity

Knowledge persistence

Model governance

Dataset lineage

Explainability

Vector intelligence

Auditability

Scalable storage

The schema is designed to support
continuous learning,
operational surveillance,
and long-term organizational memory.