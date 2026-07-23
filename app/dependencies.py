from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.oauth2 import get_current_user_token


def get_current_user(
    token_data=Depends(get_current_user_token),
    db: Session = Depends(get_db)
):
    user = (
        db.query(User)
        .filter(User.id == token_data.user_id)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found."
        )

    return user