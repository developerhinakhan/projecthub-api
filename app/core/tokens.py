import uuid
from datetime import UTC, datetime, timedelta

import jwt

from app.config import settings


def create_access_token(user_id: uuid.UUID) -> str:

    lifetime = timedelta(minutes=settings.token_expire_minutes)
    expire = datetime.now(UTC) + lifetime
    payload = {"sub": str(user_id), "exp": expire}
    return jwt.encode(payload, settings.secret_key, algorithm="HS256")
