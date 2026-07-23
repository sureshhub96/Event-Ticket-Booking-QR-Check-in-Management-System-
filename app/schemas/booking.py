from pydantic import BaseModel, Field
from datetime import datetime


class BookingCreate(BaseModel):
    event_id: int
    ticket_count: int = Field(gt=0)


class BookingUpdate(BaseModel):
    booking_status: str


class BookingResponse(BaseModel):
    id: int
    attendee_id: int
    event_id: int
    ticket_count: int
    total_amount: float
    booking_status: str
    created_at: datetime

    class Config:
        from_attributes = True