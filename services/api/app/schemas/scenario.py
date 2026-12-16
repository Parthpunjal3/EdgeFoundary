
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class ScenarioCreate(BaseModel):
    project_id: int = Field(gt=0)
    name: str = Field(min_length=2, max_length=150)
    description: str | None = None


class ScenarioUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    description: str | None = None
    status: str = Field(default="draft", max_length=50)


class ScenarioResponse(BaseModel):
    id: int
    project_id: int
    created_by: int
    name: str
    description: str | None
    status: str
    created_at: datetime
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


class ScenarioVersionCreate(BaseModel):
    schema_version: str = Field(
        default="1.0",
        min_length=1,
        max_length=20
    )

    configuration: dict[str, Any] = Field(
        description="Complete driving scenario configuration"
    )


class ScenarioVersionResponse(BaseModel):
    id: int
    scenario_id: int
    version_number: int
    schema_version: str
    configuration: dict[str, Any]
    created_by: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
