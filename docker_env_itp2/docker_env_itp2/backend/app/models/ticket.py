from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database.session import Base
from datetime import datetime, timezone


class Ticket(Base):
    __tablename__ = "tickets"

    ticket_id = Column(Integer, primary_key=True, index=True)
    purchase_date = Column(DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    invoice = Column(String(250), nullable=False)
    seat = Column(Integer, nullable=False, unique=True)
    price = Column(Integer, nullable=False)
    is_canceled = Column(Boolean, nullable=True)
    order_id = Column(Integer, ForeignKey("orders.order_id"))

    orders_tickets = relationship("Order", back_populates="tickets_orders")