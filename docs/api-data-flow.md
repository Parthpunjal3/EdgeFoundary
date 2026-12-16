
# EdgeFoundry API Data Flow

## 1. Main Architecture

```mermaid
flowchart TD
    U[User] --> F[React Frontend]
    F --> A[FastAPI Backend]
    A --> AUTH[JWT Authentication]
    AUTH --> DB[(PostgreSQL)]

    A --> Q[Redis Queue]
    Q --> W[Celery Worker]

    W --> C[CARLA Simulator]
    C --> S[Camera Frames and Ground Truth]

    S --> M[AI Model Inference]
    M --> E[Evaluation Engine]

    E --> DB
    E --> O[MinIO Object Storage]

    A --> F
    F --> U
```

## 2. Simulation Workflow

```mermaid
sequenceDiagram
    actor User
    participant Frontend
    participant API as FastAPI
    participant DB as PostgreSQL
    participant Redis
    participant Worker
    participant CARLA
    participant Evaluator

    User->>Frontend: Start simulation
    Frontend->>API: POST simulation run
    API->>DB: Create run record
    API->>Redis: Enqueue simulation task
    API-->>Frontend: Return run ID and queued status

    Redis->>Worker: Deliver task
    Worker->>CARLA: Execute scenario
    CARLA-->>Worker: Frames and ground truth
    Worker->>Evaluator: Submit simulation data
    Evaluator-->>Worker: Evaluation results
    Worker->>DB: Save results and status
    Frontend->>API: Poll run status
    API-->>Frontend: Updated status and results
```

## 3. Component Responsibilities

### Frontend
- User interaction
- Dashboard
- Scenario configuration
- Simulation monitoring
- Result visualization

### FastAPI
- Request validation
- Authentication
- Authorization
- Database operations
- Task scheduling

### PostgreSQL
- Users and projects
- Scenarios and versions
- Simulation runs
- AI models and evaluations
- Metrics and failures

### Redis and Celery
- Background task scheduling
- Simulation task execution
- Evaluation task execution
- Task status coordination

### CARLA
- Driving environment
- Vehicle and pedestrian simulation
- Camera sensor data
- Ground-truth generation

### AI Evaluation Engine
- Object detection inference
- Prediction and ground-truth matching
- Metric calculation
- Failure detection

### MinIO
- Camera frames
- Simulation videos
- Model files
- Reports and evidence

## 4. Architecture Principles

- API requests should remain responsive.
- Long-running tasks must run asynchronously.
- Database stores structured metadata.
- Object storage stores large binary files.
- Every simulation run must be traceable.
- Every evaluation must reference its simulation run and model version.
- Access must be checked at the project level.
```

### Diagram check

Save karo, phir `Ctrl + Shift + V` se Markdown Preview open karo.

Dono Mermaid diagrams render hone chahiye.

**Abhi sirf documentation hai, koi backend code change nahi karna.**

Render ho jaye toh `done` batao. Uske baad Phase 3 ka next part System Component Design hoga.