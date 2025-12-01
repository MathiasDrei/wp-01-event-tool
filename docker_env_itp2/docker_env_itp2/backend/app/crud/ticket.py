from datetime import datetime, timezone
from sqlalchemy.orm import Session
from app.models.ticket import Ticket
from app.schemas.ticket import TicketCreate
from typing import List
from fastapi import HTTPException, status


def create_ticket(*, db: Session, ticket: TicketCreate):
    db_ticket = Ticket(
        order_id = ticket.order_id,
        seat = ticket.seat,
        price = ticket.price,
        invoice = ticket.invoice
    )
    db.add(db_ticket)
    db.commit()
    db.refresh(db_ticket)
    return db_ticket

def get_ticket(*, db: Session, ticket_id: int):
    return db.query(Ticket).filter(Ticket.ticket_id == ticket_id).first()

def get_tickets(db: Session):
    return db.query(Ticket).all()

def update_ticket(db: Session, ticket_id: int, obj_in):
    db.query(Ticket).filter(Ticket.ticket_id == ticket_id).update(
        obj_in.model_dump(exclude_unset=True)
    )
    db.commit()
    return db.query(Ticket).get(ticket_id)

def delete_ticket(*, db: Session, ticket_id: int):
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

    db_ticket = db.query(Ticket).filter(Ticket.ticket_id == ticket_id).first()
    if not db_ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found",
        )
    
    db.delete(db_ticket)
    db.commit()
    return db_ticket