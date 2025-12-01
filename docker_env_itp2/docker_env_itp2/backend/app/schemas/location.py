from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class LocationBase(BaseModel):
    name: str = Field(..., min_length=5, max_length=150)
    address: str = Field(..., min_length=5, max_length=250)
    city: str = Field(..., min_length=5, max_length=50)
    country: str = Field(..., min_length=3, max_length=50)
    capacity: int

class LocationCreate(LocationBase):
    event_id: int

class LocationUpdate(LocationBase):
    pass
class LocationInDBBase(LocationBase):
    location_id : int

class Location(LocationInDBBase):
    pass