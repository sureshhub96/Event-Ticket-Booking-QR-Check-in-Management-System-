from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.booking import Booking
from app.models.event import Event
from app.models.user import User
from app.schemas.booking import BookingCreate


# ---------------------------------
# Create Booking
# ---------------------------------
def create_booking(
    booking: BookingCreate,
    db: Session,
    current_user: User
):
    # Only Attendee can book tickets
    if current_user.role != "Attendee":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only attendees can book tickets."
        )

    event = (
        db.query(Event)
        .filter(Event.id == booking.event_id)
        .first()
    )

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found."
        )

    if event.status != "Upcoming":
        raise HTTPException(
            status_code=400,
            detail="Booking allowed only for upcoming events."
        )

    if booking.ticket_count > event.available_tickets:
        raise HTTPException(
            status_code=400,
            detail="Not enough tickets available."
        )

    total_amount = booking.ticket_count * event.ticket_price

    new_booking = Booking(
        attendee_id=current_user.id,
        event_id=booking.event_id,
        ticket_count=booking.ticket_count,
        total_amount=total_amount,
        booking_status="Booked"
    )

    # Reduce available tickets
    event.available_tickets -= booking.ticket_count

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return new_booking


# ---------------------------------
# Get All Bookings
# ---------------------------------
def get_bookings(
    db: Session,
    current_user: User
):
    # Admin can see everything
    if current_user.role == "Admin":
        return db.query(Booking).all()

    # Attendee sees only own bookings
    if current_user.role == "Attendee":
        return (
            db.query(Booking)
            .filter(Booking.attendee_id == current_user.id)
            .all()
        )

    # Organizer sees bookings for their events
    if current_user.role == "Organizer":
        return (
            db.query(Booking)
            .join(Event)
            .filter(Event.organizer_id == current_user.id)
            .all()
        )

    return []


# ---------------------------------
# Get Booking By ID
# ---------------------------------
def get_booking(
    booking_id: int,
    db: Session,
    current_user: User
):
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

    # Admin
    if current_user.role == "Admin":
        return booking

    # Attendee
    if current_user.role == "Attendee":
        if booking.attendee_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail="Permission denied."
            )
        return booking

    # Organizer
    if current_user.role == "Organizer":
        event = (
            db.query(Event)
            .filter(Event.id == booking.event_id)
            .first()
        )

        if event.organizer_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail="Permission denied."
            )

        return booking

    raise HTTPException(
        status_code=403,
        detail="Permission denied."
    )

from app.schemas.booking import BookingUpdate


# ---------------------------------
# Update Booking
# ---------------------------------
def update_booking(
    booking_id: int,
    booking_data: BookingUpdate,
    db: Session,
    current_user: User
):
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

    # -----------------------------
    # Authorization
    # -----------------------------
    if current_user.role == "Attendee":
        if booking.attendee_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail="Permission denied."
            )

    elif current_user.role == "Organizer":
        if event.organizer_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail="Permission denied."
            )

    elif current_user.role != "Admin":
        raise HTTPException(
            status_code=403,
            detail="Permission denied."
        )

    # -----------------------------
    # Confirm Booking
    # -----------------------------
    if booking_data.booking_status == "Confirmed":

        if booking.booking_status == "Cancelled":
            raise HTTPException(
                status_code=400,
                detail="Cancelled booking cannot be confirmed."
            )

        booking.booking_status = "Confirmed"

    # -----------------------------
    # Cancel Booking
    # -----------------------------
    elif booking_data.booking_status == "Cancelled":

        if booking.booking_status == "Cancelled":
            raise HTTPException(
                status_code=400,
                detail="Booking already cancelled."
            )

        booking.booking_status = "Cancelled"

        # Restore tickets
        event.available_tickets += booking.ticket_count

    db.commit()
    db.refresh(booking)

    return booking