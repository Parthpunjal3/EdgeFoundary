
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class SimulationCreate(BaseModel):
    scenario_id: int = Field(gt=0)
    name: str = Field(min_length=2, max_length=150)
    configuration: dict[str, Any] = Field(default_factory=dict)


class SimulationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    scenario_id: int
    created_by: int
    name: str
    status: str
    configuration: dict[str, Any]
    started_at: datetime | None
    completed_at: datetime | None
    error_message: str | None
    created_at: datetime
    updated_at: datetime
