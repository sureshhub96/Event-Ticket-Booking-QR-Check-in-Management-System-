from fastapi import FastAPI

from app.database import Base, engine

# Import all models
from app.models.user import User
from app.models.event import Event
from app.models.booking import Booking
from app.models.checkin import CheckIn

# Import all routers
from app.routes.auth import router as auth_router
from app.routes.events import router as event_router
from app.routes.bookings import router as booking_router
from app.routes.checkin import router as checkin_router
from app.routes.reports import router as report_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Event Ticket Booking & QR Check-in Management System",
    description="""
A FastAPI backend for managing event ticket booking and QR-based attendee check-in.

### Features
- JWT Authentication
- Role-Based Authorization (Admin, Organizer, Attendee)
- Event Management
- Ticket Booking
- QR Check-in
- Reports & Search
- Pagination
""",
    version="1.0.0"
)

# Register routers
app.include_router(auth_router)
app.include_router(event_router)
app.include_router(booking_router)
app.include_router(checkin_router)
app.include_router(report_router)


@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to Event Ticket Booking & QR Check-in Management System",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "OK",
        "database": "Connected",
        "application": "Running"
    }