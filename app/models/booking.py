from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)

    attendee_id = Column(Integer, ForeignKey("users.id"))

    event_id = Column(Integer, ForeignKey("events.id"))

    ticket_count = Column(Integer, nullable=False)

    total_amount = Column(Float, nullable=False)

    booking_status = Column(String(30), nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    attendee = relationship("User", back_populates="bookings")

    event = relationship("Event", back_populates="bookings")

    checkin = relationship(
        "CheckIn",
        back_populates="booking",
        uselist=False,
        cascade="all, delete"
    )