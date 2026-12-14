
# EdgeFoundry – Risk Register

## 1. Purpose

This document identifies potential risks during the development of EdgeFoundry and defines strategies to reduce their probability and impact.

## 2. Risk Assessment Scale

Probability:
- Low: Unlikely to happen.
- Medium: May happen.
- High: Likely to happen.

Impact:
- Low: Minor effect on development.
- Medium: Causes delays or additional work.
- High: Can block major project functionality.

## 3. Technical Risks

### Risk 1: CARLA Installation and Compatibility

Probability: High
Impact: High

Description:
CARLA may have compatibility issues with the operating system, GPU, Python version, or dependencies.

Mitigation:
- Check CARLA system requirements before installation.
- Use a compatible Python environment.
- Test CARLA independently before integration.
- Document installation steps.

### Risk 2: Hardware Limitations

Probability: Medium
Impact: High

Description:
Running CARLA and AI models simultaneously may require significant GPU, RAM, and processing resources.

Mitigation:
- Check hardware requirements early.
- Start with small simulation environments.
- Reduce image resolution when appropriate.
- Use lightweight baseline models.

### Risk 3: AI Model Accuracy

Probability: Medium
Impact: High

Description:
The baseline model may produce incorrect or missed object detections.

Mitigation:
- Use a suitable pretrained model.
- Validate predictions on sample images.
- Keep model configurations consistent.
- Evaluate performance using standard metrics.

### Risk 4: Ground-Truth Data Alignment

Probability: Medium
Impact: High

Description:
Predictions and ground-truth annotations may not match because of differences in timestamps, coordinate systems, or object labels.

Mitigation:
- Define a common data format.
- Synchronize simulation frames and annotations.
- Validate coordinate transformations.
- Test evaluation logic using known examples.

### Risk 5: Backend and Simulator Integration

Probability: Medium
Impact: High

Description:
Communication between FastAPI and CARLA may fail or become unreliable.

Mitigation:
- Keep simulator integration in a separate adapter.
- Define clear interfaces.
- Test the simulator adapter independently.
- Add error handling and logging.

## 4. Development Risks

### Risk 6: Scope Creep

Probability: High
Impact: Medium

Description:
Adding advanced features before completing the MVP may delay development.

Mitigation:
- Follow the approved MVP scope.
- Prioritize core workflow.
- Move advanced features to future releases.

### Risk 7: Incorrect Architecture

Probability: Medium
Impact: High

Description:
Poor early design decisions may make future integration difficult.

Mitigation:
- Design module boundaries before implementation.
- Document API contracts.
- Review architecture before major development.

### Risk 8: Data Storage Problems

Probability: Medium
Impact: Medium

Description:
Simulation images and result files may consume significant storage.

Mitigation:
- Separate metadata from large artifacts.
- Use structured storage.
- Define retention and cleanup policies.

### Risk 9: Insufficient Testing

Probability: Medium
Impact: High

Description:
Untested modules may produce unexpected failures during integration.

Mitigation:
- Write tests for important modules.
- Test components independently.
- Perform end-to-end testing.

## 5. Project Risks

### Risk 10: Development Delays

Probability: Medium
Impact: Medium

Description:
Unexpected technical issues may affect the planned timeline.

Mitigation:
- Track weekly progress.
- Keep buffer time.
- Prioritize essential MVP features.

### Risk 11: Documentation Gaps

Probability: Medium
Impact: Low

Description:
Missing documentation may make the project difficult to maintain.

Mitigation:
- Update documentation regularly.
- Maintain setup instructions.
- Document APIs and important decisions.

## 6. Risk Monitoring

Risks will be reviewed:
- During weekly development reviews.
- Before major integrations.
- Whenever a new technical issue appears.

Each risk should be updated when its probability or impact changes.

## 7. Risk Management Principle

The project will prioritize early validation of high-impact technical risks, especially CARLA compatibility, hardware requirements, ground-truth alignment, and simulator integration.
