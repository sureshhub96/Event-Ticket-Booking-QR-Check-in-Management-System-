from pydantic import BaseModel, Field, field_validator
from datetime import date


class EventCreate(BaseModel):
    event_name: str
    venue: str
    event_date: date
    total_tickets: int = Field(gt=0)
    ticket_price: float = Field(gt=0)
    status: str

    @field_validator("event_date")
    @classmethod
    def validate_date(cls, value):
        if value <= date.today():
            raise ValueError("Event date must be in the future.")
        return value


class EventUpdate(BaseModel):
    event_name: str | None = None
    venue: str | None = None
    event_date: date | None = None
    total_tickets: int | None = None
    ticket_price: float | None = None
    status: str | None = None


class EventResponse(BaseModel):
    id: int
    event_name: str
    venue: str
    event_date: date
    total_tickets: int
    available_tickets: int
    ticket_price: float
    status: str
    organizer_id: int

    class Config:
        from_attributes = True