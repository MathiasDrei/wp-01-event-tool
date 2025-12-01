from datetime import datetime, timezone
from sqlalchemy.orm import Session
from app.models.order import Order
from app.schemas.order import OrderCreate
from app.models.ticket import Ticket
from typing import List
from fastapi import HTTPException, status


def create_order(*, db: Session, order: OrderCreate):
    db_order = Order(
        date=order.date,
        user_id=order.user_id,
        status=order.status
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def get_order(*, db: Session, order_id: int):
    return db.query(Order).filter(Order.order_id==order_id).first()

def get_orders(db: Session):
    return db.query(Order).all()

def get_tickets_by_order(db: Session, order_id: int):
    return db.query(Ticket).filter(Ticket.order_id==order_id).all()

def update_order(db: Session, order_id: int, obj_in):
    db.query(Order).filter(Order.order_id==order_id).update(
        obj_in.model_dump(exclude_unset=True)
    )
    db.commit()
    return db.query(Order).get(order_id)
