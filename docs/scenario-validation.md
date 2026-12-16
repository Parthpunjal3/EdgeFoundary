
# EdgeFoundry Scenario Validation Design

## 1. Purpose

Validate every scenario configuration before sending it to the CARLA simulator.

Validation must prevent invalid data, unsupported configurations, and execution failures.

## 2. Validation Layers

### Layer 1: Structural Validation

Check:
- Required fields exist.
- Field names are correct.
- Data types are correct.
- No unexpected fields are accepted unless explicitly supported.

### Layer 2: Value Validation

Check:
- Scenario name is not empty.
- Weather values are within valid ranges.
- Vehicle speed is non-negative.
- Simulation duration is positive.
- Sensor resolution is positive.
- Camera FOV is between 0 and 180 degrees.
- Fixed simulation time step is positive.

### Layer 3: Simulator Compatibility

Check:
- Requested CARLA map exists.
- Vehicle blueprint exists.
- Pedestrian blueprint exists.
- Required sensor blueprint exists.
- Spawn points are valid for the selected map.
- Requested actor behavior is supported.

### Layer 4: Cross-field Validation

Check:
- Actor spawn points are compatible with the selected map.
- Sensor configuration matches its sensor type.
- Simulation settings are compatible with the simulator.
- Required ego vehicle configuration is present.

## 3. Validation Workflow

1. Receive scenario creation request.
2. Validate JSON structure.
3. Validate field types.
4. Validate field values.
5. Validate cross-field dependencies.
6. Check simulator compatibility.
7. Return validation errors if invalid.
8. Save valid scenario configuration.
9. Allow simulation execution.

## 4. Validation Error Format

Example:

{
  "detail": "Scenario validation failed",
  "errors": [
    {
      "field": "weather.precipitation",
      "message": "Value must be between 0 and 100"
    },
    {
      "field": "sensors[0].resolution.width",
      "message": "Width must be greater than zero"
    }
  ]
}

## 5. Validation Responsibilities

### Backend API
- Structural validation
- Data type validation
- Value validation
- Cross-field validation

### CARLA Adapter
- Map availability
- Blueprint availability
- Spawn point compatibility
- Simulator-specific execution checks

## 6. Technology

- Pydantic for request validation.
- JSON Schema concepts for configuration structure.
- Python validation functions for cross-field rules.
- CARLA Python API for simulator compatibility checks.

## 7. Testing Requirements

Test valid and invalid configurations.

Examples:
- Missing scenario name.
- Invalid weather value.
- Unsupported map.
- Invalid vehicle blueprint.
- Negative simulation duration.
- Invalid camera resolution.
- Invalid spawn point.

## 8. Important Rules

- Invalid configurations must never reach simulation execution.
- Validation errors must identify the problematic field.
- Simulator compatibility checks must happen before execution.
- Validation must be deterministic where possible.
- Schema versions must be supported explicitly.
