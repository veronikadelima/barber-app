from uuid import UUID

from sqlalchemy.exc import IntegrityError

from app.core.exceptions import (
    ConflictError,
    NotFoundError,
    ValidationError,
)
from app.core.security import PasswordManager
from app.identity.users.model import User
from app.identity.users.repository import UserRepository
from app.identity.users.schema import UserCreate, UserUpdate


class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository
        self.db = repository.db

    def create(self, data: UserCreate) -> User:
        existing_user = self.repository.get_by_email(data.email)

        if existing_user:
            raise ConflictError("Email already registered")

        user = User(
            name=data.name,
            email=data.email,
            phone_number=data.phone_number,
            password_hash=PasswordManager.hash(data.password),
        )

        try:
            user = self.repository.create(user)
            self.db.commit()
        except IntegrityError as exc:
            self.db.rollback()
            raise ConflictError("User data conflict") from exc

        return user

    def get_by_id(self, user_id: UUID) -> User:
        user = self.repository.get_by_id(user_id)

        if user is None:
            raise NotFoundError("User not found")

        return user

    def get_all(self) -> list[User]:
        return self.repository.get_all()

    def update(self, user_id: UUID, data: UserUpdate) -> User:
        user = self.get_by_id(user_id)

        changes = data.model_dump(exclude_unset=True)

        if "email" in changes:
            existing_user = self.repository.get_by_email(
                changes["email"]
            )

            if existing_user and existing_user.id != user.id:
                raise ConflictError("Email already registered")

        for field, value in changes.items():
            setattr(user, field, value)

        try:
            user = self.repository.update(user)
            self.db.commit()
        except IntegrityError as exc:
            self.db.rollback()
            raise ConflictError("User data conflict") from exc

        return user

    def activate(self, user_id: UUID) -> User:
        user = self.get_by_id(user_id)

        if user.is_active:
            raise ValidationError("User is already active")

        user.activate()

        user = self.repository.update(user)
        self.db.commit()

        return user

    def deactivate(self, user_id: UUID) -> User:
        user = self.get_by_id(user_id)

        if not user.is_active:
            raise ValidationError("User is already inactive")

        user.deactivate()

        user = self.repository.update(user)
        self.db.commit()

        return user

    def soft_delete(self, user_id: UUID) -> None:
        user = self.get_by_id(user_id)

        self.repository.soft_delete(user)
        self.db.commit()

    def restore(self, user_id: UUID) -> User:
        user = self.repository.get_by_id_including_deleted(user_id)

        if user is None:
            raise NotFoundError("User not found")

        if not user.is_deleted:
            raise ValidationError("User is not deleted")

        user = self.repository.restore(user)
        self.db.commit()

        return user
