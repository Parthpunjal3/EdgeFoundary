
# EdgeFoundry API Contracts

## 1. General Standards

- Base URL: /api/v1
- Request format: JSON
- Response format: JSON
- Authentication: Bearer JWT
- Content-Type: application/json

## 2. Standard Error Response

All API errors should follow a consistent structure.

Example:

{
  "detail": "Project not found"
}

Validation error example:

{
  "detail": [
    {
      "type": "missing",
      "loc": ["body", "name"],
      "msg": "Field required"
    }
  ]
}

## 3. Authentication Contracts

### Register User

POST /auth/register

Request:

{
  "name": "Test User",
  "email": "test@example.com",
  "password": "SecurePassword123"
}

Response: 201 Created

{
  "id": 1,
  "name": "Test User",
  "email": "test@example.com",
  "role": "member",
  "is_active": true,
  "created_at": "2026-12-16T10:00:00Z"
}

### Login User

POST /auth/login

Request:

{
  "email": "test@example.com",
  "password": "SecurePassword123"
}

Response: 200 OK

{
  "access_token": "JWT_TOKEN",
  "token_type": "bearer"
}

### Current User

GET /auth/me

Authorization: Bearer JWT_TOKEN

Response:

{
  "id": 1,
  "name": "Test User",
  "email": "test@example.com",
  "role": "member",
  "is_active": true
}

## 4. Project Contracts

### Create Project

POST /projects/

Request:

{
  "name": "Autonomous Driving Project",
  "description": "Testing autonomous driving models"
}

Response: 201 Created

{
  "id": 1,
  "name": "Autonomous Driving Project",
  "description": "Testing autonomous driving models",
  "status": "created",
  "created_at": "2026-12-16T10:00:00Z",
  "updated_at": "2026-12-16T10:00:00Z"
}

### List Projects

GET /projects/

Response:

[
  {
    "id": 1,
    "name": "Autonomous Driving Project",
    "description": "Testing autonomous driving models",
    "status": "created"
  }
]

## 5. Scenario Contracts

### Create Scenario

POST /projects/{project_id}/scenarios/

Request:

{
  "name": "Urban Pedestrian Crossing",
  "description": "Vehicle approaches a pedestrian crossing",
  "configuration": {
    "map": "Town03",
    "weather": {
      "condition": "clear",
      "rain": 0,
      "fog": 0
    },
    "ego_vehicle": {
      "type": "vehicle.tesla.model3"
    },
    "actors": [
      {
        "type": "pedestrian",
        "behavior": "cross_road"
      }
    ]
  }
}

Response: 201 Created

{
  "id": 1,
  "project_id": 1,
  "name": "Urban Pedestrian Crossing",
  "description": "Vehicle approaches a pedestrian crossing",
  "status": "draft",
  "created_at": "2026-12-16T10:00:00Z"
}

## 6. Simulation Run Contracts

### Create Simulation Run

POST /simulation-runs/

Request:

{
  "scenario_version_id": 1
}

Response: 202 Accepted

{
  "id": 1,
  "scenario_version_id": 1,
  "status": "queued",
  "created_at": "2026-12-16T10:00:00Z"
}

### Get Simulation Status

GET /simulation-runs/{run_id}

Response:

{
  "id": 1,
  "status": "running",
  "started_at": "2026-12-16T10:05:00Z",
  "completed_at": null
}

## 7. Model Registration Contract

POST /projects/{project_id}/models/

Request:

{
  "name": "Baseline Object Detector",
  "description": "Initial object detection model",
  "framework": "pytorch"
}

Response: 201 Created

{
  "id": 1,
  "project_id": 1,
  "name": "Baseline Object Detector",
  "framework": "pytorch",
  "created_at": "2026-12-16T10:00:00Z"
}

## 8. Evaluation Contract

POST /evaluations/

Request:

{
  "simulation_run_id": 1,
  "model_version_id": 1
}

Response: 202 Accepted

{
  "id": 1,
  "simulation_run_id": 1,
  "model_version_id": 1,
  "status": "queued"
}

## 9. Evaluation Metrics Contract

GET /evaluations/{evaluation_id}/metrics

Response:

{
  "evaluation_id": 1,
  "precision": 0.91,
  "recall": 0.88,
  "map_score": 0.89,
  "average_latency": 42.5
}

## 10. Failure Contract

GET /evaluations/{evaluation_id}/failures

Response:

[
  {
    "id": 1,
    "failure_type": "missed_detection",
    "severity": "high",
    "description": "Pedestrian was not detected",
    "frame_number": 120,
    "evidence_path": "artifacts/frame_120.jpg"
  }
]

## 11. Pagination Standard

List endpoints should support:

- page: Page number, starting at 1.
- page_size: Number of records per page.
- Default page_size: 20.
- Maximum page_size: 100.

Example:

GET /projects/?page=1&page_size=20

## 12. Validation Rules

- Required fields cannot be empty.
- Email must have a valid format.
- Password must meet minimum security requirements.
- IDs must be valid positive integers.
- Scenario configuration must follow its schema.
- Metric values must be within valid ranges.
- Uploaded files must pass type and size validation.

## 13. Important Implementation Notes

- These contracts describe the planned API.
- Existing implemented endpoints may differ in some response fields.
- Contracts must be verified against actual FastAPI schemas during implementation.
- Never expose passwords, password hashes, JWT secrets, or private storage credentials.
- Long-running simulation and evaluation tasks must return identifiers without blocking API requests.
