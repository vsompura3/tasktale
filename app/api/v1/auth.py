from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.deps import get_db
from app.schemas.response import APIResponse
from app.schemas.user import UserRegister, UserLogin, UserResponse, TokenResponse, TokenRefreshRequest
from app.models.user import User
import app.services.user as user_service

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
    response_model=APIResponse[UserResponse],
)
def register_user(
    user_data: UserRegister,
    db: Session = Depends(get_db),
):
    """
    Register a new user account.
    Validates the input using UserRegister schema and forwards to the user service.
    """
    user = user_service.register(db, user_data)
    return {
        "status": True,
        "status_code": status.HTTP_201_CREATED,
        "message": "User registered successfully",
        "data": user,
    }


@router.post(
    "/login",
    status_code=status.HTTP_200_OK,
    response_model=APIResponse[TokenResponse],
)
def login_user(
    login_data: UserLogin,
    db: Session = Depends(get_db),
):
    """
    Authenticate a user with email and password.
    Returns a JWT access token if validation is successful.
    """
    token_data = user_service.login(db, login_data)
    return {
        "status": True,
        "status_code": status.HTTP_200_OK,
        "message": "Login successful",
        "data": token_data,
    }


@router.get(
    "/me",
    status_code=status.HTTP_200_OK,
    response_model=APIResponse[UserResponse],
)
def get_me(
    current_user: User = Depends(user_service.get_current_user),
):
    """
    Get current logged in user details.
    """
    return {
        "status": True,
        "status_code": status.HTTP_200_OK,
        "message": "User profile retrieved successfully",
        "data": current_user,
    }


@router.post(
    "/refresh",
    status_code=status.HTTP_200_OK,
    response_model=APIResponse[TokenResponse],
)
def refresh(
    refresh_data: TokenRefreshRequest,
    db: Session = Depends(get_db),
):
    """
    Refresh access token using a refresh token.
    """
    token_data = user_service.refresh_token(db, refresh_data.refresh_token)
    return {
        "status": True,
        "status_code": status.HTTP_200_OK,
        "message": "Token refreshed successfully",
        "data": token_data,
    }