from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.catalog.services.repository import ServiceRepository
from app.catalog.services.service import ServiceService


def get_service_service(
    db: Session = Depends(get_db),
) -> ServiceService:
    repository = ServiceRepository(db)

    return ServiceService(repository)