from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database.session import Base


class Location(Base):
    __tablename__ = "locations"

    location_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), index=True, nullable=False)
    address = Column(String(250), index=True, nullable=False)
    city = Column(String(50), index=True, nullable=False)
    country = Column(String(50), nullable=False)
    capacity = Column(Integer, nullable=True)

    events_locations = relationship("Event", back_populates="locations_events")