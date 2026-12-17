from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.identity.users.model import User


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, user: User) -> User:
        self.db.add(user)
        self.db.flush()
        self.db.refresh(user)

        return user

    def get_by_id(self, user_id: UUID) -> User | None:
        stmt = select(User).where(
            User.id == user_id,
            User.deleted_at.is_(None),
        )

        return self.db.scalar(stmt)

    def get_by_email(self, email: str) -> User | None:
        stmt = select(User).where(
            User.email == email,
        )

        return self.db.scalar(stmt)

    def get_all(self) -> list[User]:
        stmt = (
            select(User)
            .where(User.deleted_at.is_(None))
            .order_by(User.name.asc())
        )

        return list(self.db.scalars(stmt).all())

    def update(self, user: User) -> User:
        self.db.flush()
        self.db.refresh(user)

        return user

    def soft_delete(self, user: User) -> User:
        user.soft_delete()

        return self.update(user)

    def restore(self, user: User) -> User:
        user.restore()

        return self.update(user)

    def get_by_id_including_deleted(
        self,
        user_id: UUID,
    ) -> User | None:
        stmt = select(User).where(
            User.id == user_id,
        )

        return self.db.scalar(stmt)
