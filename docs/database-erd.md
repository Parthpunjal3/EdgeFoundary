
# EdgeFoundry Entity Relationship Diagram

```mermaid
erDiagram

    USERS ||--o{ PROJECTS : owns
    USERS ||--o{ PROJECT_MEMBERS : joins
    PROJECTS ||--o{ PROJECT_MEMBERS : has

    USERS ||--o{ SCENARIOS : creates
    PROJECTS ||--o{ SCENARIOS : contains
    SCENARIOS ||--o{ SCENARIO_VERSIONS : has

    USERS ||--o{ SCENARIO_VERSIONS : creates
    SCENARIO_VERSIONS ||--o{ SIMULATION_RUNS : executes

    PROJECTS ||--o{ MODELS : registers
    MODELS ||--o{ MODEL_VERSIONS : has

    SIMULATION_RUNS ||--o{ EVALUATIONS : evaluated_in
    MODEL_VERSIONS ||--o{ EVALUATIONS : used_in

    EVALUATIONS ||--o{ METRICS : produces
    EVALUATIONS ||--o{ FAILURES : detects

    SIMULATION_RUNS ||--o{ ARTIFACTS : generates
    EVALUATIONS ||--o{ ARTIFACTS : generates

    USERS {
        int id PK
        string name
        string email UK
        string hashed_password
        string role
    }

    PROJECTS {
        int id PK
        string name
        int owner_id FK
    }

    PROJECT_MEMBERS {
        int id PK
        int project_id FK
        int user_id FK
        string role
    }

    SCENARIOS {
        int id PK
        int project_id FK
        int created_by FK
        string name
    }

    SCENARIO_VERSIONS {
        int id PK
        int scenario_id FK
        int version_number
        json configuration
    }

    SIMULATION_RUNS {
        int id PK
        int scenario_version_id FK
        string status
    }

    MODELS {
        int id PK
        int project_id FK
        string name
    }

    MODEL_VERSIONS {
        int id PK
        int model_id FK
        string version
    }

    EVALUATIONS {
        int id PK
        int simulation_run_id FK
        int model_version_id FK
        float overall_score
    }

    METRICS {
        int id PK
        int evaluation_id FK
        float precision
        float recall
        float map_score
    }

    FAILURES {
        int id PK
        int evaluation_id FK
        string failure_type
        string severity
    }

    ARTIFACTS {
        int id PK
        int simulation_run_id FK
        int evaluation_id FK
        string storage_path
    }
```
