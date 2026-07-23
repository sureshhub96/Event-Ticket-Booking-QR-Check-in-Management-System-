from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.event import Event
from app.models.user import User
from app.schemas.event import EventCreate, EventUpdate


# -----------------------------
# Create Event
# -----------------------------
def create_event(
    event: EventCreate,
    db: Session,
    current_user: User
):
    # Only Admin and Organizer can create events
    if current_user.role not in ["Admin", "Organizer"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin or Organizer can create events."
        )

    new_event = Event(
        event_name=event.event_name,
        venue=event.venue,
        event_date=event.event_date,
        total_tickets=event.total_tickets,
        available_tickets=event.total_tickets,
        ticket_price=event.ticket_price,
        status=event.status,
        organizer_id=current_user.id
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event


# -----------------------------
# Get All Events
# -----------------------------
def get_events(
    db: Session,
    page: int = 1,
    limit: int = 10
):
    skip = (page - 1) * limit

    events = (
        db.query(Event)
        .offset(skip)
        .limit(limit)
        .all()
    )

    return events


# -----------------------------
# Get Event By ID
# -----------------------------
def get_event(
    event_id: int,
    db: Session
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

    return event


# -----------------------------
# Search Event
# -----------------------------
def search_events(
    keyword: str,
    db: Session
):
    events = (
        db.query(Event)
        .filter(
            or_(
                Event.event_name.ilike(f"%{keyword}%"),
                Event.venue.ilike(f"%{keyword}%")
            )
        )
        .all()
    )

    return events


# -----------------------------
# Filter by Status
# -----------------------------
def filter_events(
    status_name: str,
    db: Session
):
    return (
        db.query(Event)
        .filter(Event.status == status_name)
        .all()
    )

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.event import Event
from app.models.user import User
from app.schemas.event import EventUpdate


# ---------------------------------
# Update Event
# ---------------------------------
def update_event(
    event_id: int,
    event_data: EventUpdate,
    db: Session,
    current_user: User
):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found."
        )

    # Admin can update any event
    # Organizer can update only their own event
    if current_user.role == "Organizer":
        if event.organizer_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail="You can update only your own events."
            )

    elif current_user.role != "Admin":
        raise HTTPException(
            status_code=403,
            detail="Permission denied."
        )

    old_total = event.total_tickets
    old_available = event.available_tickets

    update_data = event_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(event, key, value)

    # Update available tickets if total tickets changed
    if event_data.total_tickets is not None:
        booked = old_total - old_available

        if event_data.total_tickets < booked:
            raise HTTPException(
                status_code=400,
                detail="Total tickets cannot be less than booked tickets."
            )

        event.available_tickets = (
            event_data.total_tickets - booked
        )

    db.commit()
    db.refresh(event)

    return event


# ---------------------------------
# Delete Event
# ---------------------------------
def delete_event(
    event_id: int,
    db: Session,
    current_user: User
):
    event = db.query(Event).filter(
        Event.id == event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found."
        )

    # Admin can delete everything
    if current_user.role == "Organizer":
        if event.organizer_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail="You can delete only your own events."
            )

    elif current_user.role != "Admin":
        raise HTTPException(
            status_code=403,
            detail="Permission denied."
        )

    db.delete(event)
    db.commit()

    return {
        "message": "Event deleted successfully."
    }

