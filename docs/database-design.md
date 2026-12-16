
# EdgeFoundry Database Design

## 1. Overview

The database stores users, projects, driving scenarios, simulation runs, AI models, evaluation results, failures, and generated artifacts.

Database: PostgreSQL

ORM: SQLAlchemy

Migration Tool: Alembic

## 2. Database Tables

### 2.1 users
Stores user account information.

- id (Primary Key)
- name
- email (Unique)
- hashed_password
- role
- is_active
- created_at
- updated_at

### 2.2 projects
Stores user-created projects.

- id (Primary Key)
- name
- description
- status
- owner_id (Foreign Key → users.id)
- created_at
- updated_at

### 2.3 project_members
Stores project collaboration and access permissions.

- id (Primary Key)
- project_id (Foreign Key → projects.id)
- user_id (Foreign Key → users.id)
- role
- joined_at

### 2.4 scenarios
Stores driving scenario information.

- id (Primary Key)
- project_id (Foreign Key → projects.id)
- name
- description
- status
- created_by (Foreign Key → users.id)
- created_at
- updated_at

### 2.5 scenario_versions
Stores versioned scenario configurations.

- id (Primary Key)
- scenario_id (Foreign Key → scenarios.id)
- version_number
- configuration (JSONB)
- created_by (Foreign Key → users.id)
- created_at

### 2.6 simulation_runs
Stores CARLA simulation execution records.

- id (Primary Key)
- scenario_version_id (Foreign Key → scenario_versions.id)
- status
- started_at
- completed_at
- error_message
- created_at

### 2.7 models
Stores registered AI models.

- id (Primary Key)
- project_id (Foreign Key → projects.id)
- name
- description
- framework
- created_at

### 2.8 model_versions
Stores individual AI model versions.

- id (Primary Key)
- model_id (Foreign Key → models.id)
- version
- model_path
- configuration (JSONB)
- created_at

### 2.9 evaluations
Stores evaluation execution results.

- id (Primary Key)
- simulation_run_id (Foreign Key → simulation_runs.id)
- model_version_id (Foreign Key → model_versions.id)
- status
- overall_score
- started_at
- completed_at
- created_at

### 2.10 metrics
Stores model evaluation metrics.

- id (Primary Key)
- evaluation_id (Foreign Key → evaluations.id)
- precision
- recall
- map_score
- average_latency
- created_at

### 2.11 failures
Stores detected AI and simulation failures.

- id (Primary Key)
- evaluation_id (Foreign Key → evaluations.id)
- failure_type
- severity
- description
- frame_number
- evidence_path
- created_at

### 2.12 artifacts
Stores references to generated files.

- id (Primary Key)
- simulation_run_id (Foreign Key → simulation_runs.id, nullable)
- evaluation_id (Foreign Key → evaluations.id, nullable)
- artifact_type
- storage_path
- created_at

## 3. Relationships

- One user can own multiple projects.
- One project can have multiple members.
- One project can contain multiple scenarios.
- One scenario can have multiple versions.
- One scenario version can have multiple simulation runs.
- One project can register multiple AI models.
- One AI model can have multiple versions.
- One simulation run can have multiple evaluations.
- One model version can be used in multiple evaluations.
- One evaluation can have multiple metrics and failures.
- One simulation run or evaluation can generate multiple artifacts.

## 4. Important Database Rules

- Email must be unique.
- A scenario version number must be unique within its scenario.
- A model version must be unique within its model.
- Project membership must be unique for each project-user pair.
- Foreign keys must maintain referential integrity.
- Scenario and model configurations use PostgreSQL JSONB.
- Large videos, images, and model files are stored in object storage, not directly in PostgreSQL.

## 5. Storage Strategy

PostgreSQL:
Structured application data.

MinIO:
Simulation videos, camera frames, model files, logs, and reports.

Redis:
Background task queue and temporary task state.

## 6. Database Constraints and Validation Rules

### 6.1 Users
- Email must be unique.
- Name cannot be empty.
- Password must always be stored as a secure hash.
- Role must be either admin or member.
- Inactive users cannot access protected APIs.

### 6.2 Projects
- Every new project must have an owner.
- Project name cannot be empty.
- Owner must reference an existing user.

### 6.3 Project Members
- A user cannot be added to the same project twice.
- (project_id, user_id) must be unique.
- Membership role must be owner, editor, or viewer.
- Only authorized project members can access project resources.

### 6.4 Scenarios
- Every scenario must belong to an existing project.
- Scenario name cannot be empty.
- Only authorized project members can create or modify scenarios.

### 6.5 Scenario Versions
- Version number must be unique within a scenario.
- Configuration must contain valid scenario settings.
- Published versions should not be modified; create a new version instead.

### 6.6 Simulation Runs
- Every run must reference an existing scenario version.
- Status must be one of:
  pending, queued, running, completed, failed, cancelled.
- Store start time, completion time, and error details.

### 6.7 Models and Model Versions
- Every model must belong to an existing project.
- Model version must be unique within its model.
- Model files must be stored in object storage.
- Model configuration must be validated before inference.

### 6.8 Evaluations
- Every evaluation must reference a simulation run and model version.
- Status must be one of:
  pending, running, completed, failed.
- Store evaluation execution timestamps.

### 6.9 Metrics and Failures
- Every metric record must reference an evaluation.
- Metric values must be within their valid ranges.
- Failure severity must be one of:
  low, medium, high, critical.

### 6.10 Artifacts
- Every artifact must reference a simulation run or evaluation.
- Artifact storage paths must be unique.
- Large files must not be stored directly in PostgreSQL.

### 6.11 General Rules
- Use foreign keys for relationships.
- Use indexes on frequently queried foreign keys.
- Use UTC timestamps.
- Use database transactions for multi-step operations.
- Never store passwords, access tokens, or secrets in plain text.
