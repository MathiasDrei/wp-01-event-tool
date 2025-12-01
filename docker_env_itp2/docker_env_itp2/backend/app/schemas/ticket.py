from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class TicketBase(BaseModel):
    seat: int
    price: int

class TicketCreate(TicketBase):
    invoice: str = Field(..., min_length=5, max_length=250)
    order_id: int

class TicketUpdate(TicketBase):
    is_canceled: Optional[bool]


class TicketInDBBase(TicketBase):
    ticket_id: int
    purchase_date: datetime

    class Config:
        from_attributes = True


class Ticket(TicketInDBBase):
    invoice: str = Field(..., min_length=5, max_length=250)
    purchase_date: datetime
    is_canceled: bool