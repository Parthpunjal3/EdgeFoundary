
# EdgeFoundry API Architecture

## 1. Overview

Backend Framework: FastAPI

API Style: REST

API Version: v1

Base URL: /api/v1

Authentication: JWT Bearer Token

Data Format: JSON

## 2. Authentication APIs

Base Path: /api/v1/auth

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /register | Register user |
| POST | /login | Login user |
| GET | /me | Get current user |
| GET | /admin-check | Verify admin access |

## 3. Project APIs

Base Path: /api/v1/projects

| Method | Endpoint | Purpose |
|---|---|---|
| POST | / | Create project |
| GET | / | List projects |
| GET | /{project_id} | Get project |
| PUT | /{project_id} | Update project |
| DELETE | /{project_id} | Delete project |

## 4. Project Membership APIs

Base Path: /api/v1/projects/{project_id}/members

| Method | Endpoint | Purpose |
|---|---|---|
| POST | / | Add project member |
| GET | / | List project members |
| PUT | /{user_id} | Update member role |
| DELETE | /{user_id} | Remove member |

## 5. Scenario APIs

Base Path: /api/v1/projects/{project_id}/scenarios

| Method | Endpoint | Purpose |
|---|---|---|
| POST | / | Create scenario |
| GET | / | List scenarios |
| GET | /{scenario_id} | Get scenario |
| PUT | /{scenario_id} | Update scenario |
| DELETE | /{scenario_id} | Delete scenario |

## 6. Scenario Version APIs

Base Path: /api/v1/scenarios/{scenario_id}/versions

| Method | Endpoint | Purpose |
|---|---|---|
| POST | / | Create new version |
| GET | / | List versions |
| GET | /{version_id} | Get version |
| POST | /{version_id}/publish | Publish version |

## 7. Simulation APIs

Base Path: /api/v1/simulation-runs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | / | Create simulation run |
| GET | / | List simulation runs |
| GET | /{run_id} | Get run details |
| POST | /{run_id}/start | Start simulation |
| POST | /{run_id}/cancel | Cancel simulation |
| GET | /{run_id}/logs | Get execution logs |

## 8. AI Model APIs

Base Path: /api/v1/projects/{project_id}/models

| Method | Endpoint | Purpose |
|---|---|---|
| POST | / | Register model |
| GET | / | List models |
| GET | /{model_id} | Get model |
| PUT | /{model_id} | Update model |
| DELETE | /{model_id} | Delete model |

## 9. Model Version APIs

Base Path: /api/v1/models/{model_id}/versions

| Method | Endpoint | Purpose |
|---|---|---|
| POST | / | Add model version |
| GET | / | List model versions |
| GET | /{version_id} | Get model version |

## 10. Evaluation APIs

Base Path: /api/v1/evaluations

| Method | Endpoint | Purpose |
|---|---|---|
| POST | / | Start evaluation |
| GET | / | List evaluations |
| GET | /{evaluation_id} | Get evaluation |
| GET | /{evaluation_id}/metrics | Get metrics |
| GET | /{evaluation_id}/failures | Get detected failures |
| GET | /{evaluation_id}/report | Generate report |

## 11. Artifact APIs

Base Path: /api/v1/artifacts

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /{artifact_id} | Get artifact details |
| GET | /{artifact_id}/download | Download artifact |
| DELETE | /{artifact_id} | Delete artifact |

## 12. API Security

- Protected endpoints require JWT authentication.
- Users can access only authorized project resources.
- Admin-only operations require admin permissions.
- Validate all incoming request data.
- Never expose password hashes or secret values.
- Use HTTP status codes correctly.

## 13. Common HTTP Status Codes

| Status | Meaning |
|---|---|
| 200 | Successful request |
| 201 | Resource created |
| 204 | Successful request with no response body |
| 400 | Bad request |
| 401 | Authentication required |
| 403 | Permission denied |
| 404 | Resource not found |
| 409 | Resource conflict |
| 422 | Validation error |
| 500 | Internal server error |

## 14. Background Processing

Long-running simulation and evaluation operations must execute through background workers.

API requests should return a task or run identifier rather than waiting for the entire operation to finish.

Redis and Celery will manage background task execution.
