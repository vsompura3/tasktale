from pydantic import BaseModel, EmailStr, Field
from uuid import UUID
from datetime import datetime
from typing import Optional


class UserRegister(BaseModel):
    """
    Schema for user registration.
    Validates that:
    1. Email is formatted correctly (e.g. user@domain.com).
    2. Password is a string of at least 6 characters to ensure minimal security.
    """
    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., min_length=6, description="User password (min 6 characters)")

    model_config = {
        "extra": "forbid"  # Reject any unrecognized extra payload attributes
    }


class UserLogin(BaseModel):
    """
    Schema for user login.
    Requires email and password inputs.
    """
    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., description="User password")

    model_config = {
        "extra": "forbid"
    }


class UserResponse(BaseModel):
    """
    Schema for returning user details.
    By using from_attributes=True, Pydantic can automatically convert SQLAlchemy ORM instances into JSON.
    We explicitly omit the password_hash to ensure sensitive data is never returned to the client.
    """
    id: UUID
    email: EmailStr
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    """
    Standard schema for returning JWT access and refresh tokens.
    """
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenRefreshRequest(BaseModel):
    """
    Schema for refreshing access tokens.
    """
    refresh_token: str = Field(..., description="Valid refresh token")

    model_config = {
        "extra": "forbid"
    }
