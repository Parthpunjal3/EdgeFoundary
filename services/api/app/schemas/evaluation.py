
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class EvaluationCreate(BaseModel):
    simulation_id: int = Field(gt=0)
    model_name: str = Field(min_length=2, max_length=150)
    model_version: str | None = Field(
        default=None,
        max_length=100
    )


class EvaluationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    simulation_id: int
    created_by: int
    model_name: str
    model_version: str | None
    status: str
    metrics: dict[str, Any]
    error_message: str | None
    started_at: datetime | None
    completed_at: datetime | None
    created_at: datetime
    updated_at: datetime
