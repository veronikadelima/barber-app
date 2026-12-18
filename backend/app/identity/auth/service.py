from uuid import UUID

from app.core.config import settings
from app.core.exceptions import UnauthorizedError
from app.core.security import PasswordManager, TokenManager
from app.identity.auth.schema import LoginRequest, TokenResponse
from app.identity.users.model import User
from app.identity.users.repository import UserRepository


class AuthService:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def login(self, data: LoginRequest) -> TokenResponse:
        user = self.repository.get_by_email(data.email)

        if user is None:
            raise UnauthorizedError("Invalid credentials")

        if not PasswordManager.verify(
            data.password,
            user.password_hash,
        ):
            raise UnauthorizedError("Invalid credentials")

        if not user.can_authenticate:
            raise UnauthorizedError("Invalid credentials")

        access_token = TokenManager.create_access_token(user.id)

        return TokenResponse(
            access_token=access_token,
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        )

    def get_current_user(self, user_id: UUID) -> User:
        user = self.repository.get_by_id(user_id)

        if user is None or not user.can_authenticate:
            raise UnauthorizedError("Invalid or inactive user")

        return user
