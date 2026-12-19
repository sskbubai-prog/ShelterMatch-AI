from datetime import datetime, timedelta, timezone

from fastapi import Depends, HTTPException, Header

from jose import jwt, JWTError

from passlib.context import CryptContext

from sqlalchemy.orm import Session

from app.config import settings

from app.database import get_db

from app.models.entities import User


password_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def hash_password(password: str):

    return password_context.hash(password)


def verify_password(password: str, hashed: str):

    return password_context.verify(
        password,
        hashed
    )


def create_access_token(username: str):

    expires = datetime.now(timezone.utc) + timedelta(
        minutes=settings.token_expire_minutes
    )

    payload = {
        "sub": username,
        "exp": expires
    }

    return jwt.encode(
        payload,
        settings.secret_key,
        algorithm="HS256"
    )


def get_current_user(
    authorization: str | None = Header(default=None),
    db: Session = Depends(get_db)
):

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    token = authorization.split(" ", 1)[1]

    try:

        payload = jwt.decode(
            token,
            settings.secret_key,
            algorithms=["HS256"]
        )

        username = payload.get("sub")

        if not username:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

    except JWTError:

        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    user = db.query(User).filter(
        User.username == username
    ).first()

    if not user:

        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user


def require_roles(*allowed_roles):

    def role_checker(
        user: User = Depends(get_current_user)
    ):

        if user.role not in allowed_roles:

            raise HTTPException(
                status_code=403,
                detail="You do not have permission"
            )

        return user

    return role_checker