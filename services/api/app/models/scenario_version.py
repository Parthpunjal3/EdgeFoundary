
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    JSON
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

from services.api.app.db.database import Base


class ScenarioVersion(Base):
    __tablename__ = "scenario_versions"

    __table_args__ = (
        UniqueConstraint(
            "scenario_id",
            "version_number",
            name="uq_scenario_version_number"
        ),
    )

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    scenario_id = Column(
        Integer,
        ForeignKey("scenarios.id"),
        nullable=False,
        index=True
    )

    version_number = Column(
        Integer,
        nullable=False
    )

    schema_version = Column(
        String(20),
        nullable=False,
        default="1.0"
    )

    configuration = Column(
        JSON().with_variant(JSONB, "postgresql"),
        nullable=False
    )

    created_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
