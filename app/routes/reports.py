from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user

from app.models.user import User

from app.schemas.event import EventResponse
from app.schemas.booking import BookingResponse

from app.services.report_service import (
    search_events,
    filter_events,
    booking_history,
    ticket_report,
    event_summary
)

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


# -------------------------------------
# Search Events
# -------------------------------------
@router.get(
    "/search",
    response_model=List[EventResponse]
)
def search(
    keyword: str,
    db: Session = Depends(get_db)
):
    return search_events(keyword, db)


# -------------------------------------
# Filter Events
# -------------------------------------
@router.get(
    "/filter",
    response_model=List[EventResponse]
)
def filter(
    status: str,
    db: Session = Depends(get_db)
):
    return filter_events(status, db)


# -------------------------------------
# Booking History
# -------------------------------------
@router.get(
    "/booking-history/{attendee_id}",
    response_model=List[BookingResponse]
)
def history(
    attendee_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return booking_history(
        attendee_id,
        db,
        current_user
    )


# -------------------------------------
# Ticket Report
# -------------------------------------
@router.get("/tickets")
def tickets(
    db: Session = Depends(get_db)
):
    return ticket_report(db)


# -------------------------------------
# Event Summary
# -------------------------------------
@router.get("/summary")
def summary(
    db: Session = Depends(get_db)
):
    return event_summary(db)