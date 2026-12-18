from datetime import datetime, timedelta, timezone
from uuid import UUID

import jwt
from pwdlib import PasswordHash

from app.core.config import settings
from app.core.exceptions import UnauthorizedError


class PasswordManager:
    _password_hash = PasswordHash.recommended()

    @classmethod
    def hash(cls, password: str) -> str:
        return cls._password_hash.hash(password)

    @classmethod
    def verify(
        cls,
        password: str,
        hashed_password: str,
    ) -> bool:
        return cls._password_hash.verify(
            password,
            hashed_password,
        )


class TokenManager:

    @staticmethod
    def create_access_token(user_id: UUID) -> str:
        now = datetime.now(timezone.utc)

        expires_at = now + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )

        payload = {
            "sub": str(user_id),
            "iat": now,
            "exp": expires_at,
            "type": "access",
        }

        return jwt.encode(
            payload,
            settings.SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM,
        )

    @staticmethod
    def decode_access_token(token: str) -> UUID:
        try:
            payload = jwt.decode(
                token,
                settings.SECRET_KEY,
                algorithms=[settings.JWT_ALGORITHM],
                options={
                    "require": ["sub", "iat", "exp", "type"]
                },
            )

            if payload.get("type") != "access":
                raise UnauthorizedError("Invalid token type")

            return UUID(payload["sub"])

        except jwt.ExpiredSignatureError as exc:
            raise UnauthorizedError("Token has expired") from exc

        except (jwt.InvalidTokenError, ValueError, TypeError) as exc:
            raise UnauthorizedError("Invalid token") from exc