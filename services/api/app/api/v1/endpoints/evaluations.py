
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from services.api.app.db.session import get_db
from services.api.app.models.evaluation import Evaluation
from services.api.app.models.simulation import Simulation
from services.api.app.models.scenario import Scenario
from services.api.app.models.project import Project
from services.api.app.models.user import User

from services.api.app.schemas.evaluation import (
    EvaluationCreate,
    EvaluationResponse,
)

from services.api.app.core.dependencies import get_current_user
from services.api.app.core.roles import UserRole


router = APIRouter(
    prefix="/evaluations",
    tags=["Evaluations"]
)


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


# Helper: Get evaluations accessible to current user
def get_accessible_evaluations(
    db: Session,
    current_user: User
):
    query = db.query(Evaluation).join(
        Simulation,
        Evaluation.simulation_id == Simulation.id
    ).join(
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


# 1. Create an evaluation
@router.post(
    "/",
    response_model=EvaluationResponse,
    status_code=status.HTTP_201_CREATED
)
def create_evaluation(
    evaluation_data: EvaluationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    simulation = get_accessible_simulations(
        db,
        current_user
    ).filter(
        Simulation.id == evaluation_data.simulation_id
    ).first()

    if simulation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Simulation not found"
        )

    new_evaluation = Evaluation(
        simulation_id=simulation.id,
        created_by=current_user.id,
        model_name=evaluation_data.model_name,
        model_version=evaluation_data.model_version,
        status="pending",
        metrics={}
    )

    db.add(new_evaluation)
    db.commit()
    db.refresh(new_evaluation)

    return new_evaluation


# 2. Get all accessible evaluations
@router.get(
    "/",
    response_model=list[EvaluationResponse]
)
def get_evaluations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_accessible_evaluations(
        db,
        current_user
    ).order_by(
        Evaluation.created_at.desc()
    ).all()


# 3. Get a single evaluation
@router.get(
    "/{evaluation_id}",
    response_model=EvaluationResponse
)
def get_evaluation(
    evaluation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    evaluation = get_accessible_evaluations(
        db,
        current_user
    ).filter(
        Evaluation.id == evaluation_id
    ).first()

    if evaluation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Evaluation not found"
        )

    return evaluation
