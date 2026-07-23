from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.booking import Booking
from app.models.checkin import CheckIn
from app.models.event import Event
from app.models.user import User


# -------------------------------------
# QR Check-in
# -------------------------------------
def checkin_booking(
    booking_id: int,
    db: Session,
    current_user: User
):
    # Only Admin and Organizer can check in attendees
    if current_user.role not in ["Admin", "Organizer"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin or Organizer can perform check-in."
        )

    booking = (
        db.query(Booking)
        .filter(Booking.id == booking_id)
        .first()
    )

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found."
        )

    event = (
        db.query(Event)
        .filter(Event.id == booking.event_id)
        .first()
    )

    # Organizer can check in only their own event
    if (
        current_user.role == "Organizer"
        and event.organizer_id != current_user.id
    ):
        raise HTTPException(
            status_code=403,
            detail="You can check-in only your own event attendees."
        )

    if booking.booking_status == "Cancelled":
        raise HTTPException(
            status_code=400,
            detail="Cancelled booking cannot check in."
        )

    existing = (
        db.query(CheckIn)
        .filter(CheckIn.booking_id == booking_id)
        .first()
    )

    if existing:
        raise HTTPException(
            status_code=400,
            detail="QR already used."
        )

    checkin = CheckIn(
        booking_id=booking.id
    )

    db.add(checkin)
    db.commit()
    db.refresh(checkin)

    return checkin


# -------------------------------------
# Event Attendees
# -------------------------------------
def event_attendees(
    event_id: int,
    db: Session,
    current_user: User
):
    event = (
        db.query(Event)
        .filter(Event.id == event_id)
        .first()
    )

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found."
        )

    if (
        current_user.role == "Organizer"
        and event.organizer_id != current_user.id
    ):
        raise HTTPException(
            status_code=403,
            detail="Permission denied."
        )

    if current_user.role not in ["Admin", "Organizer"]:
        raise HTTPException(
            status_code=403,
            detail="Permission denied."
        )

    attendees = (
        db.query(Booking)
        .filter(
            Booking.event_id == event_id,
            Booking.booking_status != "Cancelled"
        )
        .all()
    )

    return attendees