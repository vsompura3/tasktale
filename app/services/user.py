import uuid
from fastapi import Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.core.deps import get_db
from app.core.security import hash_password, verify_password, create_access_token, create_refresh_token, decode_token
import app.repositories.user as user_repository
from app.schemas.user import UserRegister, UserLogin
from app.exceptions.task import CustomException

# HTTPBearer intercepts requests, looking for the 'Authorization: Bearer <token>' header
security = HTTPBearer()


def register(db: Session, user_data: UserRegister):
    """
    Business logic for registering a new user.
    1. Verifies if email is already taken.
    2. Hashes the password using bcrypt.
    3. Saves the user record.
    """
    existing_user = user_repository.get_user_by_email(db, user_data.email)
    if existing_user:
        raise CustomException(
            status_code=status.HTTP_400_BAD_REQUEST,
            message="Email already registered",
        )
    
    hashed_pwd = hash_password(user_data.password)
    return user_repository.create_user(db, user_data.email, hashed_pwd)


def login(db: Session, login_data: UserLogin):
    """
    Business logic for logging in a user.
    1. Finds user by email.
    2. Verifies hashed password.
    3. Generates signed JWT access & refresh tokens.
    """
    user = user_repository.get_user_by_email(db, login_data.email)
    if not user or not verify_password(login_data.password, user.password_hash):
        raise CustomException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message="Invalid email or password",
        )
    
    access_token = create_access_token(data={"sub": str(user.id)})
    refresh_token_val = create_refresh_token(data={"sub": str(user.id)})
    return {
        "access_token": access_token,
        "refresh_token": refresh_token_val,
        "token_type": "bearer",
    }


def refresh_token(db: Session, refresh_token_str: str):
    """
    Business logic for refreshing an access token.
    1. Decodes and verifies the refresh token.
    2. Validates token type.
    3. Retrieves the user record to verify existence.
    4. Generates a new access token and a new refresh token.
    """
    payload = decode_token(refresh_token_str)
    if payload.get("type") != "refresh":
        raise CustomException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message="Invalid token type",
        )
    
    user_id_str = payload.get("sub")
    if not user_id_str:
        raise CustomException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message="Invalid token payload",
        )
    try:
        user_id = uuid.UUID(user_id_str)
    except ValueError:
        raise CustomException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message="Invalid user ID format in token",
        )
    
    user = user_repository.get_user_by_id(db, user_id)
    if not user:
        raise CustomException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message="User not found",
        )
    
    new_access_token = create_access_token(data={"sub": str(user.id)})
    new_refresh_token = create_refresh_token(data={"sub": str(user.id)})
    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer",
    }


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db),
):
    """
    FastAPI security dependency to retrieve the current logged-in user.
    - Decodes and validates the JWT signature and expiration.
    - Ensures the token type is 'access'.
    - Retrieves the user record matching the token's subject ID.
    - Returns the User object if authorized, else raises 401.
    """
    token = credentials.credentials
    payload = decode_token(token)
    if payload.get("type") != "access":
        raise CustomException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message="Invalid token type",
        )
        
    user_id_str = payload.get("sub")
    if not user_id_str:
        raise CustomException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message="Invalid token payload",
        )
    try:
        user_id = uuid.UUID(user_id_str)
    except ValueError:
        raise CustomException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message="Invalid user ID format in token",
        )
    
    user = user_repository.get_user_by_id(db, user_id)
    if not user:
        raise CustomException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message="User not found",
        )
    return user
