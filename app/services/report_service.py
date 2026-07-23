from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.event import Event
from app.models.booking import Booking
from app.models.user import User


# --------------------------------------
# Search Events
# --------------------------------------
def search_events(keyword: str, db: Session):
    return (
        db.query(Event)
        .filter(
            or_(
                Event.event_name.ilike(f"%{keyword}%"),
                Event.venue.ilike(f"%{keyword}%")
            )
        )
        .all()
    )


# --------------------------------------
# Filter Events
# --------------------------------------
def filter_events(status: str, db: Session):
    return (
        db.query(Event)
        .filter(Event.status == status)
        .all()
    )


# --------------------------------------
# Booking History
# --------------------------------------
def booking_history(
    attendee_id: int,
    db: Session,
    current_user: User
):
    if current_user.role == "Attendee":
        if attendee_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail="Permission denied."
            )

    return (
        db.query(Booking)
        .filter(
            Booking.attendee_id == attendee_id
        )
        .all()
    )


# --------------------------------------
# Ticket Report
# --------------------------------------
def ticket_report(db: Session):

    events = db.query(Event).all()

    report = []

    for event in events:

        sold = (
            event.total_tickets
            - event.available_tickets
        )

        report.append(
            {
                "event_id": event.id,
                "event_name": event.event_name,
                "venue": event.venue,
                "sold_tickets": sold,
                "available_tickets": event.available_tickets
            }
        )

    return report


# --------------------------------------
# Event Summary
# --------------------------------------
def event_summary(db: Session):

    total_events = db.query(Event).count()

    total_bookings = db.query(Booking).count()

    total_users = db.query(User).count()

    return {
        "total_events": total_events,
        "total_bookings": total_bookings,
        "total_users": total_users
    }