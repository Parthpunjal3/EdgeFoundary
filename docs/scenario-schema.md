
# EdgeFoundry Scenario Schema

## 1. Overview

A scenario defines a reproducible autonomous-driving test environment.

Format: JSON

Schema Version: 1.0

Simulator: CARLA

## 2. Main Scenario Structure

A scenario contains:

1. Basic information
2. Map configuration
3. Weather configuration
4. Ego vehicle
5. Other actors
6. Traffic configuration
7. Sensors
8. Execution settings

## 3. Example Scenario Configuration

```json
{
  "schema_version": "1.0",
  "name": "Urban Pedestrian Crossing",
  "description": "Test pedestrian detection in an urban environment",

  "map": {
    "name": "Town03"
  },

  "weather": {
    "cloudiness": 20,
    "precipitation": 0,
    "precipitation_deposits": 0,
    "wind_intensity": 10,
    "fog_density": 0,
    "sun_altitude_angle": 70
  },

  "ego_vehicle": {
    "blueprint": "vehicle.tesla.model3",
    "spawn_point": 10,
    "target_speed": 30
  },

  "actors": [
    {
      "type": "pedestrian",
      "blueprint": "walker.pedestrian.0001",
      "spawn_point": 15,
      "behavior": "cross_road"
    }
  ],

  "traffic": {
    "vehicle_count": 5,
    "pedestrian_count": 2
  },

  "sensors": [
    {
      "type": "rgb_camera",
      "position": {
        "x": 1.5,
        "y": 0,
        "z": 2.4
      },
      "resolution": {
        "width": 1280,
        "height": 720
      },
      "fov": 90
    }
  ],

  "execution": {
    "duration_seconds": 60,
    "fixed_delta_seconds": 0.05,
    "random_seed": 42
  }
}
```

## 4. Field Descriptions

### Basic Information
- schema_version: Configuration format version.
- name: Scenario name.
- description: Scenario purpose.

### Map
- name: CARLA map identifier.

### Weather
- cloudiness: Cloud cover, 0–100.
- precipitation: Rain intensity, 0–100.
- precipitation_deposits: Water accumulation, 0–100.
- wind_intensity: Wind strength, 0–100.
- fog_density: Fog intensity, 0–100.
- sun_altitude_angle: Sun angle in degrees.

### Ego Vehicle
- blueprint: CARLA vehicle blueprint.
- spawn_point: Map spawn point identifier.
- target_speed: Target speed in km/h.

### Actors
- type: Actor category.
- blueprint: CARLA actor blueprint.
- spawn_point: Actor spawn point.
- behavior: Defined actor behavior.

### Traffic
- vehicle_count: Number of background vehicles.
- pedestrian_count: Number of background pedestrians.

### Sensors
- type: Sensor type.
- position: Sensor position relative to the vehicle.
- resolution: Image width and height.
- fov: Camera field of view in degrees.

### Execution
- duration_seconds: Maximum simulation duration.
- fixed_delta_seconds: Simulation time step.
- random_seed: Seed for reproducible execution.

## 5. Validation Rules

- Scenario name is required.
- Map name must be supported by the simulator.
- Weather values must be within their defined ranges.
- Vehicle and actor blueprints must be valid.
- Spawn points must exist on the selected map.
- Sensor resolution must use positive dimensions.
- Camera FOV must be greater than 0 and less than 180.
- Simulation duration must be positive.
- Fixed time step must be positive.
- Random seed must be an integer.

## 6. Versioning Rules

- Every scenario has a unique ID.
- Every configuration revision creates a new scenario version.
- Published versions are immutable.
- Every simulation run references an exact scenario version.
- Historical versions must remain accessible.

## 7. Important Implementation Notes

- This is the planned EdgeFoundry scenario format.
- Actual CARLA blueprint and map availability must be checked by the simulator adapter.
- The backend must validate configuration before execution.
- CARLA-specific settings must remain inside the simulator adapter.
- Future schema changes must use explicit schema versions.
