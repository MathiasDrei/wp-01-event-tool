from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.crud import order as crud
from app.schemas import order as schemas
from app.api.deps import SessionDep, get_current_user


router = APIRouter()
router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/create", response_model=schemas.Order)
def create_order(db: SessionDep, order: schemas.OrderCreate):
    return crud.create_order(db, order=order)

@router.get("/{order_id}", response_model=schemas.Order)
def get_order(db: SessionDep, order_id: int):
    return crud.get_order(db=db, order_id=order_id)

@router.get("/", response_model=List[schemas.Order])
def get_orders(db: SessionDep):
    return crud.get_orders(db=db)

@router.delete("/{order_id}", response_model=schemas.Order)
def delete_order(db: SessionDep, order_id: int):
    return crud.delete_order(db=db, order_id=order_id)