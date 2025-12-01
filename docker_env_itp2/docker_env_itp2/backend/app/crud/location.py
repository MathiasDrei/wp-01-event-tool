from datetime import datetime, timezone
from sqlalchemy.orm import Session
from app.models.location import Location
from app.schemas.location import LocationCreate
from app.models.event import Event
from typing import List
from fastapi import HTTPException, status


def create_location(*, db: Session, location: LocationCreate):
    db_location = Location(
        name=location.name,
        address=location.address,
        city=location.city,
        country=location.country,
        capacity=location.capacity,
        event_id=location.event_id
    )
    db.add(db_location)
    db.commit()
    db.refresh(db_location)
    return db_location

def get_location(*, db: Session, location_id: int):
    return db.query(Location).filter(Location.location_id==location_id).first()

def get_locations(db: Session):
    return db.query(Location).all()

def get_events_by_location(db: Session, location_id: int) -> List[Event]:
    return db.query(Event).filter(Event.location_id==location_id).all()

def update_location(db: Session, location_id: int, obj_in):
    db.query(Location).filter(Location.location_id==location_id).update(
        obj_in.model_dump(exclude_unset=True)
    )
    db.commit()
    return db.query(Location).get(location_id)

def delete_location(*, db: Session, location_id: int):
    db_location = db.query(Location).filter(Location.location_id==location_id).first()
    if not db_location:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Location not found",
        )
    db.delete(db_location)
    db.commit()
    return db_location