from datetime import time
from uuid import UUID

from sqlalchemy import select, text
from sqlalchemy.orm import Session

from app.scheduling.business_hours.model import BusinessHours


class BusinessHoursRepository:
    
    LOCK_KEY = 1001

    def __init__(self, db: Session) -> None:
        self.db = db

    def acquire_write_lock(self) -> None:
        self.db.execute(
            text("SELECT pg_advisory_xact_lock(:lock_key)"),
            {"lock_key": self.LOCK_KEY},
        )

    def create(self, business_hours: BusinessHours) -> BusinessHours:
        self.db.add(business_hours)
        self.db.flush()
        self.db.refresh(business_hours)

        return business_hours

    def get_by_id(self, business_hours_id: UUID) -> BusinessHours | None:
        statement = select(BusinessHours).where(
            BusinessHours.id == business_hours_id,
        )

        return self.db.scalar(statement)

    def get_all(self) -> list[BusinessHours]:
        statement = select(BusinessHours).order_by(
            BusinessHours.day_of_week.asc(),
            BusinessHours.opening_time.asc(),
        )

        return list(self.db.scalars(statement).all())

    def get_active(self) -> list[BusinessHours]:
        statement = (
            select(BusinessHours)
            .where(BusinessHours.is_active.is_(True))
            .order_by(
                BusinessHours.day_of_week.asc(),
                BusinessHours.opening_time.asc(),
            )
        )

        return list(self.db.scalars(statement).all())

    def get_by_day(self, day_of_week: int) -> list[BusinessHours]:
        statement = (
            select(BusinessHours)
            .where(BusinessHours.day_of_week == day_of_week)
            .order_by(BusinessHours.opening_time.asc())
        )

        return list(self.db.scalars(statement).all())

    def get_active_by_day(
        self,
        day_of_week: int,
    ) -> list[BusinessHours]:
        statement = (
            select(BusinessHours)
            .where(
                BusinessHours.day_of_week == day_of_week,
                BusinessHours.is_active.is_(True),
            )
            .order_by(BusinessHours.opening_time.asc())
        )

        return list(self.db.scalars(statement).all())

    def get_overlapping(
        self,
        day_of_week: int,
        opening_time: time,
        closing_time: time,
        exclude_id: UUID | None = None,
    ) -> list[BusinessHours]:
        statement = select(BusinessHours).where(
            BusinessHours.day_of_week == day_of_week,
            BusinessHours.is_active.is_(True),
            BusinessHours.opening_time < closing_time,
            BusinessHours.closing_time > opening_time,
        )

        if exclude_id is not None:
            statement = statement.where(
                BusinessHours.id != exclude_id,
            )

        statement = statement.order_by(
            BusinessHours.opening_time.asc(),
        )

        return list(self.db.scalars(statement).all())

    def update(
        self,
        business_hours: BusinessHours,
    ) -> BusinessHours:
        self.db.flush()
        self.db.refresh(business_hours)

        return business_hours