
# EdgeFoundry – Project Overview

## 1. Project Name
EdgeFoundry

## 2. Project Description
EdgeFoundry is a platform designed to test, evaluate, and analyze autonomous driving AI models in simulated environments.

It allows developers and researchers to create driving scenarios, run simulations, evaluate AI model predictions, identify failures, and generate performance reports.

## 3. Problem Statement
Testing autonomous driving AI models in real-world environments can be expensive, time-consuming, and potentially dangerous.

Developers also need a structured way to evaluate model performance across different driving conditions and identify weaknesses.

EdgeFoundry aims to solve these problems through simulation-based testing and automated evaluation.

## 4. Main Objectives
- Create and manage driving scenarios.
- Run scenarios using the CARLA simulator.
- Process camera frames using AI models.
- Compare model predictions with ground-truth data.
- Calculate evaluation metrics.
- Identify and inspect model failures.
- Generate and export evaluation reports.

## 5. Target Users
- AI/ML Engineers
- Autonomous Driving Researchers
- Computer Vision Developers
- Automotive Technology Teams
- Students and Researchers

## 6. Core Workflow
1. Create a driving scenario.
2. Configure simulation parameters.
3. Execute the scenario in CARLA.
4. Capture simulation data and camera frames.
5. Run an AI model on the captured frames.
6. Compare predictions with ground-truth data.
7. Calculate performance metrics.
8. Identify failures and inspect evidence.
9. Generate an evaluation report.

## 7. Technology Stack

### Frontend
- React
- TypeScript
- Tailwind CSS

### Backend
- Python
- FastAPI
- Pydantic
- SQLAlchemy

### Database and Background Processing
- PostgreSQL
- Redis
- Celery

### AI and Simulation
- CARLA Simulator
- PyTorch
- OpenCV

### Infrastructure
- Docker
- GitHub Actions
- MinIO

## 8. Expected Outcome
A working platform where users can test autonomous driving AI models through simulated driving scenarios, analyze their performance, identify failures, and export evaluation results.
