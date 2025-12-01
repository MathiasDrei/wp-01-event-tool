from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class OrderBase(BaseModel):
    status: bool

class OrderCreate(OrderBase):
    date: datetime
    user_id : int

class OrderUpdate(OrderBase):
    pass

class OrderInDBBase(BaseModel):
    order_id: int

class Order(OrderInDBBase):
    date: datetime
    status: bool
