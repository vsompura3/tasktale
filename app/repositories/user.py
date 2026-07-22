from sqlalchemy.orm import Session
from pydantic import UUID4
from app.models.user import User


def get_user_by_id(db: Session, user_id: UUID4) -> User | None:
    """
    Look up a user in the database by their unique UUID.
    Used by the auth dependency to load the current logged-in user.
    """
    return db.get(User, user_id)


def get_user_by_email(db: Session, email: str) -> User | None:
    """
    Look up a user in the database by their email address.
    Used during registration to prevent duplicate accounts and during login to verify credentials.
    """
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, email: str, password_hash: str) -> User:
    """
    Insert a new user record into the database.
    Expects the password to have already been hashed in the service layer.
    """
    user = User(email=email, password_hash=password_hash)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
