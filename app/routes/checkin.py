from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user

from app.models.user import User

from app.schemas.booking import BookingResponse
from app.schemas.checkin import CheckInResponse

from app.services.checkin_service import (
    checkin_booking,
    event_attendees
)

router = APIRouter(
    prefix="",
    tags=["QR Check-In"]
)


# -------------------------------------
# QR Check-in
# -------------------------------------
@router.post(
    "/checkin/{booking_id}",
    response_model=CheckInResponse
)
def check_in(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return checkin_booking(
        booking_id,
        db,
        current_user
    )


# -------------------------------------
# Event Attendees
# -------------------------------------
@router.get(
    "/events/{event_id}/attendees",
    response_model=List[BookingResponse]
)
def get_attendees(
    event_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return event_attendees(
        event_id,
        db,
        current_user
    )