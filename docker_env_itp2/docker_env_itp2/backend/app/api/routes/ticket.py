from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.crud import ticket as crud
from app.schemas import ticket as schemas
from app.api.deps import SessionDep, get_current_user


router = APIRouter()
router = APIRouter(prefix="/tickets", tags=["tickets"])

@router.post("/create", response_model=schemas.Ticket)
def create_ticket(db: SessionDep, ticket: schemas.TicketCreate):
    return crud.create_ticket(db, ticket=ticket)

@router.get("/{ticket_id}", response_model=schemas.Ticket)
def get_ticket(db: SessionDep, ticket_id: int):
    return crud.get_ticket(db=db, ticket_id=ticket_id)

@router.get("/", response_model=List[schemas.Ticket])
def get_files(db: SessionDep):
    return crud.get_tickets(db=db)

@router.delete("/{ticket_id}", response_model=schemas.Ticket)
def delete_ticket(db: SessionDep, ticket_id: int):
    return crud.delete_ticket(db=db, ticket_id=ticket_id)