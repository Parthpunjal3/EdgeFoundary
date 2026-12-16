
# EdgeFoundry System Component Design

## 1. Overview

EdgeFoundry is divided into independent components. Each component has a specific responsibility.

## 2. Core Components

### 2.1 Frontend Component
Technology: React, TypeScript, Tailwind CSS

Responsibilities:
- User authentication interface
- Project dashboard
- Scenario creation and configuration
- Simulation monitoring
- Evaluation result visualization
- Reports and exports

Location: apps/web/

### 2.2 API Component
Technology: FastAPI

Responsibilities:
- REST API endpoints
- Request validation
- Authentication and authorization
- Project and scenario management
- Simulation and evaluation requests
- Database communication

Location: services/api/

### 2.3 Database Component
Technology: PostgreSQL, SQLAlchemy, Alembic

Responsibilities:
- Store user and project information
- Store scenario configurations and versions
- Store simulation and evaluation records
- Store model metadata and metrics
- Maintain relationships and constraints

Location: services/api/app/db/

### 2.4 Authentication Component
Technology: JWT, pwdlib, Argon2

Responsibilities:
- User registration and login
- Password hashing and verification
- JWT creation and verification
- Role-based authorization
- Project-level access control

Location: services/api/app/core/

### 2.5 Scenario Management Component

Responsibilities:
- Create driving scenarios
- Configure weather and maps
- Configure vehicles and pedestrians
- Manage scenario versions
- Validate scenario configurations

Planned location: services/api/app/

### 2.6 Simulation Management Component

Responsibilities:
- Create simulation runs
- Start and cancel simulations
- Track execution status
- Store simulation logs
- Coordinate background execution

Planned location: services/api/app/

### 2.7 Simulator Adapter Component
Technology: Python, CARLA API

Responsibilities:
- Connect to CARLA
- Load maps and environments
- Spawn vehicles and pedestrians
- Configure weather and sensors
- Execute scenarios
- Capture camera frames and ground truth

Location: adapters/simulator-carla/

### 2.8 AI Model Adapter Component
Technology: Python, PyTorch, OpenCV

Responsibilities:
- Load AI models
- Manage model configurations
- Run object detection inference
- Process camera frames
- Normalize model predictions

Location: adapters/model-baseline/

### 2.9 Evaluation Engine Component

Responsibilities:
- Compare predictions with ground truth
- Calculate precision and recall
- Calculate mAP and latency
- Detect missed and false detections
- Generate evaluation results

Location: services/evaluator/

### 2.10 Background Worker Component
Technology: Celery, Redis

Responsibilities:
- Execute simulation tasks
- Execute inference tasks
- Run evaluation tasks
- Handle retries and failures
- Update task status

Location: services/worker/

### 2.11 Artifact Storage Component
Technology: MinIO

Responsibilities:
- Store simulation videos
- Store camera frames
- Store model files
- Store failure evidence
- Store evaluation reports

## 3. Component Communication

- Frontend communicates with FastAPI through REST APIs.
- FastAPI communicates with PostgreSQL through SQLAlchemy.
- FastAPI submits long-running jobs to Redis.
- Celery workers consume background tasks.
- Workers communicate with CARLA and AI adapters.
- Evaluation results are saved in PostgreSQL.
- Large files are stored in MinIO.

## 4. Design Principles

- Keep components modular.
- Avoid unnecessary dependencies between services.
- Use clear input and output contracts.
- Keep long-running operations outside API request handlers.
- Make simulation and evaluation tasks traceable.
- Centralize configuration and error handling.
- Make components independently testable.

## 5. Current Implementation Status

Implemented:
- FastAPI foundation
- Authentication
- Project management
- PostgreSQL connection
- Alembic migrations
- Initial automated tests

Planned:
- Scenario management
- Simulation management
- CARLA adapter
- AI inference adapter
- Evaluation engine
- Redis and Celery workers
- MinIO integration
- React frontend
