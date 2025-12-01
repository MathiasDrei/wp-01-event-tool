from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.database.session import Base
from datetime import datetime, timezone

class Order(Base):
    __tablename__ = "orders"

    order_id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime, default=datetime.utcnow, nullable=False)
    status = Column(Boolean, default=True)
    user_id = Column(Integer, ForeignKey("users.id"))

    users_orders = relationship("User", back_populates="orders_users")
    tickets_orders = relationship("Ticket", back_populates="orders_tickets")