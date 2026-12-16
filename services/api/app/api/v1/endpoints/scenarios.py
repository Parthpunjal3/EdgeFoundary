
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from services.api.app.db.session import get_db
from services.api.app.models.scenario import Scenario
from services.api.app.models.project import Project
from services.api.app.models.user import User

from services.api.app.schemas.scenario import (
    ScenarioCreate,
    ScenarioUpdate,
    ScenarioResponse
)

from services.api.app.core.dependencies import get_current_user
from services.api.app.core.roles import UserRole


router = APIRouter(
    prefix="/scenarios",
    tags=["Scenarios"]
)


# Helper: Check whether user can access the project
def get_accessible_project(
    db: Session,
    project_id: int,
    current_user: User
):
    query = db.query(Project).filter(
        Project.id == project_id
    )

    if current_user.role != UserRole.ADMIN.value:
        query = query.filter(
            Project.owner_id == current_user.id
        )

    return query.first()


# Helper: Get scenarios accessible to the current user
def get_accessible_scenarios(
    db: Session,
    current_user: User
):
    query = db.query(Scenario).join(
        Project,
        Scenario.project_id == Project.id
    )

    if current_user.role != UserRole.ADMIN.value:
        query = query.filter(
            Project.owner_id == current_user.id
        )

    return query


# 1. Create a scenario
@router.post(
    "/",
    response_model=ScenarioResponse,
    status_code=status.HTTP_201_CREATED
)
def create_scenario(
    scenario_data: ScenarioCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    project = get_accessible_project(
        db,
        scenario_data.project_id,
        current_user
    )

    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    new_scenario = Scenario(
        project_id=project.id,
        created_by=current_user.id,
        name=scenario_data.name,
        description=scenario_data.description
    )

    db.add(new_scenario)
    db.commit()
    db.refresh(new_scenario)

    return new_scenario


# 2. Get all accessible scenarios
@router.get(
    "/",
    response_model=list[ScenarioResponse]
)
def get_scenarios(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_accessible_scenarios(
        db,
        current_user
    ).all()


# 3. Get a single scenario
@router.get(
    "/{scenario_id}",
    response_model=ScenarioResponse
)
def get_scenario(
    scenario_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    scenario = get_accessible_scenarios(
        db,
        current_user
    ).filter(
        Scenario.id == scenario_id
    ).first()

    if scenario is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scenario not found"
        )

    return scenario


# 4. Update a scenario
@router.put(
    "/{scenario_id}",
    response_model=ScenarioResponse
)
def update_scenario(
    scenario_id: int,
    scenario_data: ScenarioUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    scenario = get_accessible_scenarios(
        db,
        current_user
    ).filter(
        Scenario.id == scenario_id
    ).first()

    if scenario is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scenario not found"
        )

    scenario.name = scenario_data.name
    scenario.description = scenario_data.description
    scenario.status = scenario_data.status

    db.commit()
    db.refresh(scenario)

    return scenario


# 5. Delete a scenario
@router.delete("/{scenario_id}")
def delete_scenario(
    scenario_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    scenario = get_accessible_scenarios(
        db,
        current_user
    ).filter(
        Scenario.id == scenario_id
    ).first()

    if scenario is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scenario not found"
        )

    db.delete(scenario)
    db.commit()

    return {
        "message": "Scenario deleted successfully",
        "scenario_id": scenario_id
    }
