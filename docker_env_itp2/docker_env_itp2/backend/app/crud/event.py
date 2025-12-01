from datetime import datetime, timezone
from sqlalchemy.orm import Session
from app.models.event import Event
from app.schemas.event import EventCreate
from typing import List
from fastapi import HTTPException, status


def create_event(*, db: Session, event: EventCreate):
    db_event = Event(
        title=event.title,
        description=event.description,
        date=event.date,
        location=event.location_id,
        user_id=event.user_id
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event

def get_event(*, db: Session, event_id: int):
    return db.query(Event).filter(Event.event_id == event_id).first()

def get_events(db: Session):
    return db.query(Event).all()

def update_event(db: Session, event_id: int, obj_in):
    db.query(Event).filter(Event.event_id == event_id).update(
        obj_in.model_dump(exclude_unset=True)
    )
    db.commit()
    return db.query(Event).get(event_id)

def delete_event(*, db: Session, event_id: int):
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

    db_event = db.query(Event).filter(Event.id == event_id).first()
    if not db_event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found",
        )
    db.delete(db_event)
    db.commit()
    return db_event