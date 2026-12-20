from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.scheduling.business_hours.repository import BusinessHoursRepository
from app.scheduling.business_hours.service import BusinessHoursService


def get_business_hours_service(
    db: Session = Depends(get_db),
) -> BusinessHoursService:
    repository = BusinessHoursRepository(db)

    return BusinessHoursService(repository)