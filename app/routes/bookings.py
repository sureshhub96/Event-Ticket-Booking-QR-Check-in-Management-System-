from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user

from app.models.user import User

from app.schemas.booking import (
    BookingCreate,
    BookingUpdate,
    BookingResponse
)

from app.services.booking_service import (
    create_booking,
    get_bookings,
    get_booking,
    update_booking
)

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)


# ------------------------------------
# Create Booking
# ------------------------------------
@router.post(
    "",
    response_model=BookingResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_booking(
    booking: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_booking(
        booking,
        db,
        current_user
    )


# ------------------------------------
# Get All Bookings
# ------------------------------------
@router.get(
    "",
    response_model=List[BookingResponse]
)
def get_all_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_bookings(
        db,
        current_user
    )


# ------------------------------------
# Get Booking By ID
# ------------------------------------
@router.get(
    "/{booking_id}",
    response_model=BookingResponse
)
def get_single_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_booking(
        booking_id,
        db,
        current_user
    )


# ------------------------------------
# Update Booking
# ------------------------------------
@router.put(
    "/{booking_id}",
    response_model=BookingResponse
)
def update_single_booking(
    booking_id: int,
    booking: BookingUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return update_booking(
        booking_id,
        booking,
        db,
        current_user
    )