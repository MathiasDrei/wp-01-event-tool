from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class EventBase(BaseModel):
    title: str = Field(..., min_length=5, max_length=50)
    description: str
    date: datetime
    location_id: int

class EventCreate(EventBase):
    user_id: int

class EventUpdate(EventBase):
    pass


class EventInDBBase(EventBase):
    event_id: int

    class Config:
        from_attributes = True


class Event(EventInDBBase):
    pass
