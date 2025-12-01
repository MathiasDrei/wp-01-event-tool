from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate
from app.models.order import Order
from app.core.security import get_password_hash, verify_password
from datetime import datetime, timezone
from typing import List
from fastapi import HTTPException, status



def create_user(*, db: Session, user: UserCreate):
    db_user = User(
        username=user.username,
        email=user.email,
        role=user.role,
        hashed_password=get_password_hash(user.password),
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def create_superuser(*, db: Session, user: UserCreate):
    db_user = User(
        username=user.username,
        email=user.email,
        hashed_password=get_password_hash(user.password),
        is_superuser=True,
        created_at=datetime.now(timezone.utc).isoformat(),
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_user(*, db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


def get_users(db: Session):
    return db.query(User).all()

def get_orders_by_user(db: Session, user_id: int) -> List[Order]:
    return db.query(Order).filter(Order.user_id==user_id).all()


def authenticate_user(*, db: Session, email: str, password: str):
    db_user = db.query(User).filter(User.email == email).first()
    if not db_user:
        return None
    if not verify_password(password, str(db_user.hashed_password)):
        return None
    return db_user


def get_user_by_email(*, db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def delete_user(*, db: Session, user_id: int):
    """
    Delete a user by ID, restricted to superusers.

    Args:
        db (Session): The database session.
        user_id (int): ID of the user to delete.

    Raises:
        HTTPException: if the user is not found.

    Returns:
        dict: A message confirming successful deletion.
    """

    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    db.delete(db_user)
    db.commit()
    return db_user