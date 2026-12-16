
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from services.api.app.db.session import get_db
from services.api.app.models.simulation import Simulation
from services.api.app.models.scenario import Scenario
from services.api.app.models.project import Project
from services.api.app.models.user import User

from services.api.app.schemas.simulation import (
    SimulationCreate,
    SimulationResponse,
)

from services.api.app.core.dependencies import get_current_user
from services.api.app.core.roles import UserRole


router = APIRouter(
    prefix="/simulations",
    tags=["Simulations"]
)


# Helper: Get scenarios accessible to current user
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


# Helper: Get simulations accessible to current user
def get_accessible_simulations(
    db: Session,
    current_user: User
):
    query = db.query(Simulation).join(
        Scenario,
        Simulation.scenario_id == Scenario.id
    ).join(
        Project,
        Scenario.project_id == Project.id
    )

    if current_user.role != UserRole.ADMIN.value:
        query = query.filter(
            Project.owner_id == current_user.id
        )

    return query


# 1. Create a simulation
@router.post(
    "/",
    response_model=SimulationResponse,
    status_code=status.HTTP_201_CREATED
)
def create_simulation(
    simulation_data: SimulationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    scenario = get_accessible_scenarios(
        db,
        current_user
    ).filter(
        Scenario.id == simulation_data.scenario_id
    ).first()

    if scenario is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scenario not found"
        )

    new_simulation = Simulation(
        scenario_id=scenario.id,
        created_by=current_user.id,
        name=simulation_data.name,
        configuration=simulation_data.configuration
    )

    db.add(new_simulation)
    db.commit()
    db.refresh(new_simulation)

    return new_simulation


# 2. Get all accessible simulations
@router.get(
    "/",
    response_model=list[SimulationResponse]
)
def get_simulations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_accessible_simulations(
        db,
        current_user
    ).order_by(
        Simulation.created_at.desc()
    ).all()


# 3. Get a single simulation
@router.get(
    "/{simulation_id}",
    response_model=SimulationResponse
)
def get_simulation(
    simulation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    simulation = get_accessible_simulations(
        db,
        current_user
    ).filter(
        Simulation.id == simulation_id
    ).first()

    if simulation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Simulation not found"
        )

    return simulation
