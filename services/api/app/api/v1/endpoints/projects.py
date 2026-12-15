
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from services.api.app.db.session import get_db
from services.api.app.models.project import Project
from services.api.app.models.user import User

from services.api.app.schemas.project import (
    ProjectCreate,
    ProjectUpdate,
    ProjectResponse
)

from services.api.app.core.dependencies import get_current_user
from services.api.app.core.roles import UserRole


router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)


# Helper: Get projects accessible to the current user
def get_accessible_projects(
    db: Session,
    current_user: User
):
    query = db.query(Project)

    if current_user.role != UserRole.ADMIN.value:
        query = query.filter(
            Project.owner_id == current_user.id
        )

    return query


# 1. Create a new project
@router.post(
    "/",
    response_model=ProjectResponse,
    status_code=status.HTTP_201_CREATED
)
def create_project(
    project_data: ProjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_project = Project(
        name=project_data.name,
        description=project_data.description,
        owner_id=current_user.id
    )

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return new_project


# 2. Get all accessible projects
@router.get(
    "/",
    response_model=list[ProjectResponse]
)
def get_projects(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_accessible_projects(
        db,
        current_user
    ).all()


# 3. Get a single project by ID
@router.get(
    "/{project_id}",
    response_model=ProjectResponse
)
def get_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    project = get_accessible_projects(
        db,
        current_user
    ).filter(
        Project.id == project_id
    ).first()

    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    return project


# 4. Update an accessible project
@router.put(
    "/{project_id}",
    response_model=ProjectResponse
)
def update_project(
    project_id: int,
    project_data: ProjectUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    project = get_accessible_projects(
        db,
        current_user
    ).filter(
        Project.id == project_id
    ).first()

    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    project.name = project_data.name
    project.description = project_data.description

    db.commit()
    db.refresh(project)

    return project


# 5. Delete an accessible project
@router.delete("/{project_id}")
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    project = get_accessible_projects(
        db,
        current_user
    ).filter(
        Project.id == project_id
    ).first()

    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )

    db.delete(project)
    db.commit()

    return {
        "message": "Project deleted successfully",
        "project_id": project_id
    }
