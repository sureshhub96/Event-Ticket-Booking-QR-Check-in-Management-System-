from typing import List

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.event import (
    EventCreate,
    EventUpdate,
    EventResponse
)
from app.services.event_service import (
    create_event,
    get_events,
    get_event,
    update_event,
    delete_event,
    search_events,
    filter_events
)

router = APIRouter(
    prefix="/events",
    tags=["Events"]
)


# -----------------------------
# Create Event
# -----------------------------
@router.post(
    "",
    response_model=EventResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_event(
    event: EventCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_event(
        event,
        db,
        current_user
    )


# -----------------------------
# Get All Events
# -----------------------------
@router.get(
    "",
    response_model=List[EventResponse]
)
def get_all_events(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return get_events(
        db,
        page,
        limit
    )


# -----------------------------
# Search Events
# -----------------------------
@router.get(
    "/search",
    response_model=List[EventResponse]
)
def search_event(
    keyword: str,
    db: Session = Depends(get_db)
):
    return search_events(
        keyword,
        db
    )


# -----------------------------
# Filter by Status
# -----------------------------
@router.get(
    "/filter",
    response_model=List[EventResponse]
)
def filter_event(
    status: str,
    db: Session = Depends(get_db)
):
    return filter_events(
        status,
        db
    )


# -----------------------------
# Get Event by ID
# -----------------------------
@router.get(
    "/{event_id}",
    response_model=EventResponse
)
def get_single_event(
    event_id: int,
    db: Session = Depends(get_db)
):
    return get_event(
        event_id,
        db
    )


# -----------------------------
# Update Event
# -----------------------------
@router.put(
    "/{event_id}",
    response_model=EventResponse
)
def update_single_event(
    event_id: int,
    event: EventUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return update_event(
        event_id,
        event,
        db,
        current_user
    )


# -----------------------------
# Delete Event
# -----------------------------
@router.delete(
    "/{event_id}"
)
def remove_event(
    event_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return delete_event(
        event_id,
        db,
        current_user
    )