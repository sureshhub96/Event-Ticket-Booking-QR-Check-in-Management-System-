from sqlalchemy import Column, Integer, String, Float, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)

    event_name = Column(String(200), nullable=False)

    venue = Column(String(200), nullable=False)

    event_date = Column(Date, nullable=False)

    total_tickets = Column(Integer, nullable=False)

    available_tickets = Column(Integer, nullable=False)

    ticket_price = Column(Float, nullable=False)

    status = Column(String(30), nullable=False)

    organizer_id = Column(Integer, ForeignKey("users.id"))

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    organizer = relationship("User", back_populates="events")

    bookings = relationship(
        "Booking",
        back_populates="event",
        cascade="all, delete"
    )