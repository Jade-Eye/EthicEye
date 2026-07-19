# EthicEye
# Frontend Architecture

Version: 1.0

Document Type:
Frontend Engineering Specification

Status:
Draft

Technology Stack

PHP 8.3+

MVC Architecture

HTML5

CSS3

Bootstrap 5 (or AdminLTE)

JavaScript ES2023

Chart.js

DataTables

Axios

WebSocket

FastAPI REST API

JWT Authentication

---

# Table of Contents

1. Purpose
2. Frontend Philosophy
3. Architectural Principles
4. Technology Stack
5. High-Level Architecture
6. Project Structure
7. MVC Pattern
8. Routing
9. Layout System
10. Authentication
11. Dashboard Architecture
12. Runtime Monitoring
13. Developer Studio
14. Knowledge Studio
15. Analytics Dashboard
16. Component Library
17. API Integration
18. State Management
19. WebSocket Integration
20. File Upload System
21. Theme & Styling
22. Responsive Design
23. Error Handling
24. Performance
25. Security
26. Testing
27. Coding Standards
28. Accessibility
29. Future Evolution
30. Summary

---

# 1. Purpose

Defines the implementation architecture of the
EthicEye PHP frontend.

The frontend is responsible for presenting
information, managing user interaction,
and communicating with the FastAPI backend.

No business logic exists in the frontend.

---

# 2. Frontend Philosophy

The frontend must be

Modern

Responsive

Modular

Maintainable

Accessible

Fast

Consistent

API-Driven

---

# 3. Architectural Principles

MVC

Component Reuse

Single Responsibility

REST Integration

Responsive Design

Security by Default

Real-Time Updates

Minimal Client Logic

---

# 4. Technology Stack

Language

PHP 8.3+

Frontend

HTML5

CSS3

Bootstrap 5

JavaScript ES2023

Libraries

Axios

Chart.js

DataTables

SweetAlert2

Choices.js

Viewer.js

WebSocket API

---

# 5. High-Level Architecture

Browser

↓

PHP MVC

↓

REST API Client

↓

FastAPI Backend

↓

PostgreSQL

↓

AI Engine

---

# 6. Project Structure

frontend/

├── app/
│
├── controllers/
│
├── models/
│
├── views/
│
├── layouts/
│
├── components/
│
├── partials/
│
├── middleware/
│
├── helpers/
│
├── services/
│
├── assets/
│
│   ├── css/
│   ├── js/
│   ├── images/
│   ├── fonts/
│
├── public/
│
├── storage/
│
├── config/
│
├── routes/
│
├── websocket/
│
└── tests/

---

# 7. MVC Pattern

Controller

Receives requests

↓

Calls Service

↓

Receives API Response

↓

Loads View

↓

Returns HTML

Views never communicate directly
with FastAPI.

---

# 8. Routing

Examples

/

/login

/dashboard

/cameras

/videos

/datasets

/annotations

/training

/models

/deployments

/runtime

/knowledge

/analytics

/settings

/developer

---

# 9. Layout System

layouts/

master.php

guest.php

dashboard.php

developer.php

Components

Sidebar

Top Navigation

Breadcrumb

Footer

Notification Panel

Search Bar

Theme Switcher

---

# 10. Authentication

JWT

Login

Logout

Refresh Token

Session Validation

Role Checking

Automatic Redirect

---

# 11. Dashboard Architecture

Dashboard modules

System Health

Recent Incidents

Camera Status

Runtime Status

GPU Usage

Knowledge Growth

Model Performance

Notifications

Quick Actions

---

# 12. Runtime Monitoring

Live Camera Grid

Alerts

Incidents

GPU Usage

CPU Usage

Memory Usage

Queue Status

Inference Status

Connection Status

---

# 13. Developer Studio

Modules

Dataset Studio

Annotation Studio

Training Studio

Model Registry

Deployment Studio

Knowledge Studio

Experiment Dashboard

System Configuration

---

# 14. Knowledge Studio

Features

Knowledge Graph

Evidence Graph

Similarity Search

Unknown Events

Recommendations

Relationship Explorer

Timeline

---

# 15. Analytics Dashboard

Charts

Daily Incidents

Detection Accuracy

Dataset Growth

Training Metrics

Runtime Performance

Knowledge Expansion

Deployment History

Operator Activity

---

# 16. Component Library

Reusable Components

Button

Card

Modal

Alert

Toast

Badge

Table

Form

Pagination

Chart

Timeline

Tree View

Image Viewer

Video Player

Breadcrumb

Each component has one responsibility.

---

# 17. API Integration

Frontend never accesses database.

Communication

Controller

↓

Service

↓

Axios

↓

FastAPI

↓

JSON

↓

Controller

↓

View

---

# 18. State Management

Stores

Current User

Theme

Language

Filters

Pagination

Selected Camera

Notifications

Current Dataset

Session

State is lightweight and page-scoped.

---

# 19. WebSocket Integration

Live Streams

Camera Updates

Training Logs

Runtime Metrics

Alert Notifications

Incident Notifications

Knowledge Updates

Deployment Progress

---

# 20. File Upload System

Supports

Videos

Images

Datasets

Model Files

Reports

Exports

Progress Bar

Pause/Resume (Future)

Drag & Drop

Validation

---

# 21. Theme & Styling

Light Theme

Dark Theme

System Theme

Consistent Design Tokens

Spacing

Typography

Icons

Colors

Animations

---

# 22. Responsive Design

Desktop

Laptop

Tablet

Mobile (Administrative)

Adaptive Grid Layout

Flexible Cards

Responsive Tables

Collapsible Sidebar

---

# 23. Error Handling

User-Friendly Messages

Validation Errors

API Errors

Network Errors

Unauthorized Access

Retry Actions

Fallback Screens

---

# 24. Performance

Lazy Loading

Minified Assets

Image Optimization

Caching

Virtualized Tables

Debounced Search

Progressive Loading

---

# 25. Security

JWT Storage

CSRF Protection

XSS Prevention

Content Security Policy

HTTPS Only

Input Sanitization

Role Validation

Session Timeout

---

# 26. Testing

Unit Testing

UI Testing

Accessibility Testing

Browser Compatibility

Responsive Testing

Performance Testing

---

# 27. Coding Standards

PSR-12

Reusable Components

Small Controllers

Thin Views

No Business Logic in Views

Consistent Naming

Comment Complex Logic

---

# 28. Accessibility

WCAG 2.2

Keyboard Navigation

Screen Reader Support

Color Contrast

Focus Indicators

Accessible Forms

---

# 29. Future Evolution

PWA Support

Offline Mode

Electron Desktop Client

Mobile Companion

Plugin Marketplace

Theme Marketplace

Multi-Tenant Branding

---

# 30. Summary

The EthicEye frontend is a modern,
modular,
MVC-based presentation layer.

It communicates exclusively through
the FastAPI REST API,
supports real-time monitoring through
WebSockets,
and provides specialized interfaces
for Operators, Reviewers,
Developers, and Administrators.

Its architecture emphasizes
maintainability,
responsiveness,
security,
and long-term scalability.