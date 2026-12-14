
# EdgeFoundry – Project Scope

## 1. Project Scope

EdgeFoundry will provide a simulation-based environment to test and evaluate autonomous driving AI models.

The initial version will focus on scenario creation, simulation execution, AI inference, performance evaluation, failure analysis, and report generation.

## 2. In-Scope Features (MVP)

### 2.1 Scenario Management
- Create driving scenarios.
- Configure weather conditions.
- Configure traffic conditions.
- Configure simulation parameters.
- Save and manage scenarios.

### 2.2 Simulation
- Integrate with CARLA Simulator.
- Execute configured driving scenarios.
- Capture camera frames and simulation data.
- Store simulation results.

### 2.3 AI Model Integration
- Integrate a baseline object detection model.
- Process captured camera frames.
- Generate object detection predictions.
- Store model outputs.

### 2.4 Evaluation Engine
- Compare predictions with ground-truth data.
- Calculate precision, recall, and F1-score.
- Calculate additional supported evaluation metrics.
- Identify incorrect or missed detections.

### 2.5 Failure Analysis
- Display detected model failures.
- Show relevant camera frames as evidence.
- Allow users to inspect failure details.

### 2.6 Reports
- Generate evaluation summaries.
- Display important metrics.
- Export evaluation results.

## 3. Out-of-Scope Features (Initial MVP)

The following features will not be part of the initial MVP:

- Fully autonomous real-world vehicle control.
- Physical vehicle integration.
- Training large AI models from scratch.
- Advanced multi-agent simulation.
- Fully automated scenario generation using natural language.
- Advanced scenario mining and mutation.
- Commercial cloud deployment at large scale.

These features may be considered in future versions.

## 4. Target Platform

Initial development will target:

- Desktop web browsers.
- Local development environment.
- CARLA-compatible simulation environment.

## 5. MVP Success Criteria

The MVP will be considered successful when:

1. A user can create and save a driving scenario.
2. The system can execute the scenario in CARLA.
3. Camera frames can be processed by a baseline AI model.
4. Predictions can be evaluated against ground-truth data.
5. Evaluation metrics can be calculated.
6. Failures can be inspected with visual evidence.
7. Results can be exported as a report.

## 6. Future Scope

After the MVP, the project may include:

- Natural-language-to-scenario generation.
- Automated scenario mutation.
- Advanced failure discovery.
- Multiple AI model comparisons.
- Advanced analytics and visualization.
- Cloud-based execution and collaboration.
