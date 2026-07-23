from fastapi import HTTPException, status

# -----------------------------
# Role Constants
# -----------------------------

ADMIN = "Admin"
ORGANIZER = "Organizer"
ATTENDEE = "Attendee"

VALID_ROLES = [
    ADMIN,
    ORGANIZER,
    ATTENDEE
]


# -----------------------------
# Validate Role
# -----------------------------

def validate_role(role: str):
    if role not in VALID_ROLES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Role must be one of {VALID_ROLES}"
        )


# -----------------------------
# Admin Only
# -----------------------------

def require_admin(user):
    if user.role != ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required."
        )


# -----------------------------
# Organizer or Admin
# -----------------------------

def require_organizer(user):
    if user.role not in [ADMIN, ORGANIZER]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Organizer access required."
        )


# -----------------------------
# Attendee Only
# -----------------------------

def require_attendee(user):
    if user.role != ATTENDEE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Attendee access required."
        )


# -----------------------------
# Organizer Own Event
# -----------------------------

def require_event_owner(user, event):
    if user.role == ADMIN:
        return

    if user.role == ORGANIZER:
        if event.organizer_id != user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can manage only your own events."
            )
        return

    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Permission denied."
    )