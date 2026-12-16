
# EdgeFoundry Component Interaction Diagram

## 1. Component Architecture

```mermaid
flowchart TB
    USER[User]

    subgraph CLIENT["Client Layer"]
        WEB[React Frontend]
    end

    subgraph BACKEND["Backend Layer"]
        API[FastAPI API]
        AUTH[Authentication]
        SCENARIO[Scenario Management]
        SIM[Simulation Management]
    end

    subgraph DATA["Data Layer"]
        DB[(PostgreSQL)]
        REDIS[(Redis)]
        MINIO[(MinIO)]
    end

    subgraph PROCESSING["Processing Layer"]
        WORKER[Celery Worker]
        CARLA[CARLA Adapter]
        MODEL[AI Model Adapter]
        EVAL[Evaluation Engine]
    end

    USER --> WEB
    WEB <--> API
    API --> AUTH
    API --> SCENARIO
    API --> SIM

    API <--> DB
    API --> REDIS
    API <--> MINIO

    REDIS --> WORKER
    WORKER <--> CARLA
    WORKER <--> MODEL
    WORKER --> EVAL

    CARLA --> MINIO
    MODEL --> EVAL
    EVAL --> DB
    EVAL --> MINIO
```

## 2. Component Responsibilities

| Component | Main Responsibility |
|---|---|
| React Frontend | User interface |
| FastAPI | API request handling |
| Authentication | Verify user identity |
| Scenario Management | Manage driving scenarios |
| Simulation Management | Manage simulation runs |
| PostgreSQL | Structured data storage |
| Redis | Background task queue |
| Celery Worker | Execute background tasks |
| CARLA Adapter | Driving simulation |
| AI Model Adapter | Object detection |
| Evaluation Engine | Calculate metrics and failures |
| MinIO | Store large files and artifacts |

## 3. Main Execution Flow

1. User creates a project.
2. User configures a driving scenario.
3. Backend validates the scenario.
4. User requests a simulation run.
5. Backend creates a run record.
6. Background task is submitted to Redis.
7. Celery worker executes the task.
8. CARLA generates camera frames and ground truth.
9. AI model processes the frames.
10. Evaluation engine calculates metrics.
11. Results are stored in PostgreSQL.
12. Evidence files are stored in MinIO.
13. Frontend displays the results.

## 4. Failure Handling

- API validation failures return appropriate HTTP errors.
- Failed simulation tasks record an error status.
- Worker tasks support controlled retries.
- Evaluation failures are logged.
- Generated artifacts must be associated with their run or evaluation.
