from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.crud import event as crud
from app.schemas import event as schemas
from app.api.deps import SessionDep, get_current_user


router = APIRouter()
router = APIRouter(prefix="/events", tags=["events"])

@router.post("/create", response_model=schemas.Event)
def create_event(db: SessionDep, event: schemas.EventCreate):
    return crud.create_event(db, event=event)

@router.get("/{event_id}", response_model=schemas.Event)
def get_event(db: SessionDep, event_id: int):
    return crud.get_event(db=db, event_id=event_id)

@router.get("/", response_model=List[schemas.Event])
def get_events(db: SessionDep):
    return crud.get_events(db=db)

@router.delete("/{event_id}", response_model=schemas.Event)
def delete_event(db: SessionDep, event_id: int):
    return crud.delete_event(db=db, event_id=event_id)