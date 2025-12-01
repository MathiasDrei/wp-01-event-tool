from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.crud import location as crud
from app.schemas import location as schemas
from app.api.deps import SessionDep, get_current_user


router = APIRouter()
router = APIRouter(prefix="/locations", tags=["locations"])

@router.post("/create", response_model=schemas.Location)
def create_location(db: SessionDep, location: schemas.LocationCreate):
    return crud.create_location(db, location=location)

@router.get("/{location_id}", response_model=schemas.Location)
def get_location(db: SessionDep, location_id: int):
    return crud.get_location(db=db, location_id=location_id)

@router.get("/", response_model=List[schemas.Location])
def get_locations(db: SessionDep):
    return crud.get_locations(db=db)

@router.delete("/{location_id}", response_model=schemas.Location)
def delete_location(db: SessionDep, location_id: int):
    return crud.delete_location(db=db, location_id=location_id)