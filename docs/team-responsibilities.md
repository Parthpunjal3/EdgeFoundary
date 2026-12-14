
# EdgeFoundry – Team Responsibilities

## 1. Project Management

Responsibilities:
- Manage project timeline.
- Track development progress.
- Maintain project documentation.
- Monitor risks and issues.
- Ensure milestones are completed.

## 2. Frontend Development

Technology:
- React
- TypeScript
- Tailwind CSS

Responsibilities:
- Build the user dashboard.
- Develop scenario creation interface.
- Display simulation status.
- Display evaluation results.
- Build failure analysis interface.
- Integrate frontend with backend APIs.

## 3. Backend Development

Technology:
- Python
- FastAPI
- Pydantic
- SQLAlchemy

Responsibilities:
- Develop REST APIs.
- Implement business logic.
- Manage scenario data.
- Handle simulation requests.
- Manage evaluation requests.
- Integrate backend with database.
- Handle communication between modules.

## 4. Database Management

Technology:
- PostgreSQL

Responsibilities:
- Design database schema.
- Create database tables.
- Manage users and scenarios.
- Store simulation records.
- Store evaluation results.
- Maintain data consistency.

## 5. Simulation Engineering

Technology:
- CARLA Simulator
- Python

Responsibilities:
- Configure CARLA environment.
- Create and execute driving scenarios.
- Manage simulation settings.
- Capture camera frames.
- Collect ground-truth data.
- Transfer simulation outputs to backend.

## 6. AI/ML Engineering

Technology:
- PyTorch
- OpenCV

Responsibilities:
- Integrate baseline object detection model.
- Process camera frames.
- Generate object detection predictions.
- Compare predictions with ground truth.
- Calculate evaluation metrics.
- Identify model failures.

## 7. Testing and Quality Assurance

Technology:
- Pytest
- API testing tools

Responsibilities:
- Test backend APIs.
- Test frontend functionality.
- Test database operations.
- Test simulator integration.
- Validate evaluation results.
- Identify and fix bugs.
- Perform end-to-end testing.

## 8. DevOps and Deployment

Technology:
- Docker
- GitHub Actions

Responsibilities:
- Configure development environment.
- Create Docker configurations.
- Manage application services.
- Configure CI/CD pipelines.
- Prepare deployment environment.
- Monitor application reliability.

## 9. Current Project Ownership

Initial development model:
- One primary developer.

The primary developer will initially manage all responsibilities.

Work will be divided module-wise rather than by individual team members.

As the project grows, responsibilities can be assigned to dedicated team members.

## 10. Development Principle

Each module should have:
- Clearly defined responsibilities.
- Documented inputs and outputs.
- Defined integration points.
- Testing requirements.
- Version-controlled code.
