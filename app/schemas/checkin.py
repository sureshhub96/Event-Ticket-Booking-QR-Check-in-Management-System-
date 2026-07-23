from pydantic import BaseModel
from datetime import datetime


class CheckInResponse(BaseModel):
    id: int
    booking_id: int
    checkin_time: datetime

    class Config:
        from_attributes = True