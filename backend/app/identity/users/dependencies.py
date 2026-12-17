from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.identity.users.repository import UserRepository
from app.identity.users.service import UserService


def get_user_service(
    db: Session = Depends(get_db),
) -> UserService:
    repository = UserRepository(db)

    return UserService(repository)
