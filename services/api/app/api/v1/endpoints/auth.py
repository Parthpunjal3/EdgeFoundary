
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from services.api.app.db.session import get_db
from services.api.app.models.user import User

from services.api.app.schemas.user import (
    UserCreate,
    UserResponse,
    UserLogin,
    TokenResponse
)

from services.api.app.core.security import (
    hash_password,
    verify_password
)

from services.api.app.core.jwt import create_access_token

from services.api.app.core.dependencies import (
    get_current_user,
    require_role
)

from services.api.app.core.roles import UserRole


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# 1. User Registration
@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    new_user = User(
        name=user_data.name,
        email=user_data.email,
        hashed_password=hash_password(user_data.password),
        role=UserRole.MEMBER.value
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# 2. User Login
@router.post(
    "/login",
    response_model=TokenResponse
)
def login_user(
    login_data: UserLogin,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.email == login_data.email
    ).first()

    if not user or not verify_password(
        login_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is inactive"
        )

    access_token = create_access_token(user.id)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# 3. Get Current Logged-in User
@router.get(
    "/me",
    response_model=UserResponse
)
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return current_user


# 4. Admin-only Endpoint
@router.get(
    "/admin-check",
    response_model=UserResponse
)
def admin_only(
    current_user: User = Depends(
        require_role(UserRole.ADMIN)
    )
):
    return current_user
