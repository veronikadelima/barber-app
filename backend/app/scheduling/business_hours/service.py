from datetime import time
from uuid import UUID

from app.core.exceptions import (
    ConflictError,
    NotFoundError,
    ValidationError,
)
from app.scheduling.business_hours.model import BusinessHours
from app.scheduling.business_hours.repository import BusinessHoursRepository
from app.scheduling.business_hours.schema import (
    BusinessHoursCreate,
    BusinessHoursUpdate,
)


class BusinessHoursService:
    def __init__(self, repository: BusinessHoursRepository) -> None:
        self.repository = repository
        self.db = repository.db

    def _validate_time_range(
        self,
        opening_time: time,
        closing_time: time,
    ) -> None:
        if opening_time >= closing_time:
            raise ValidationError(
                "Opening time must be before closing time"
            )

    def _validate_overlap(
        self,
        day_of_week: int,
        opening_time: time,
        closing_time: time,
        exclude_id: UUID | None = None,
    ) -> None:
        overlapping = self.repository.get_overlapping(
            day_of_week=day_of_week,
            opening_time=opening_time,
            closing_time=closing_time,
            exclude_id=exclude_id,
        )

        if overlapping:
            raise ConflictError(
                "Business hours overlap with an existing active period"
            )

    def create(self, data: BusinessHoursCreate) -> BusinessHours:
        try:
            self.repository.acquire_write_lock()

            self._validate_time_range(
                opening_time=data.opening_time,
                closing_time=data.closing_time,
            )

            self._validate_overlap(
                day_of_week=data.day_of_week,
                opening_time=data.opening_time,
                closing_time=data.closing_time,
            )

            business_hours = BusinessHours(**data.model_dump())

            business_hours = self.repository.create(business_hours)

            self.db.commit()

            return business_hours

        except Exception:
            self.db.rollback()
            raise

    def get_by_id(self, business_hours_id: UUID) -> BusinessHours:
        business_hours = self.repository.get_by_id(business_hours_id)

        if business_hours is None:
            raise NotFoundError("Business hours not found")

        return business_hours

    def get_all(self) -> list[BusinessHours]:
        return self.repository.get_all()

    def get_active(self) -> list[BusinessHours]:
        return self.repository.get_active()

    def get_by_day(self, day_of_week: int) -> list[BusinessHours]:
        return self.repository.get_by_day(day_of_week)

    def get_active_by_day(self, day_of_week: int) -> list[BusinessHours]:
        return self.repository.get_active_by_day(day_of_week)

    def update(
        self,
        business_hours_id: UUID,
        data: BusinessHoursUpdate,
    ) -> BusinessHours:
        try:
            self.repository.acquire_write_lock()

            business_hours = self.get_by_id(business_hours_id)

            update_data = data.model_dump(exclude_unset=True)

            day_of_week = update_data.get(
                "day_of_week",
                business_hours.day_of_week,
            )

            opening_time = update_data.get(
                "opening_time",
                business_hours.opening_time,
            )

            closing_time = update_data.get(
                "closing_time",
                business_hours.closing_time,
            )

            self._validate_time_range(
                opening_time=opening_time,
                closing_time=closing_time,
            )

            if business_hours.is_active:
                self._validate_overlap(
                    day_of_week=day_of_week,
                    opening_time=opening_time,
                    closing_time=closing_time,
                    exclude_id=business_hours.id,
                )

            for field, value in update_data.items():
                setattr(business_hours, field, value)

            business_hours = self.repository.update(business_hours)

            self.db.commit()

            return business_hours

        except Exception:
            self.db.rollback()
            raise

    def activate(self, business_hours_id: UUID) -> BusinessHours:
        try:
            self.repository.acquire_write_lock()

            business_hours = self.get_by_id(business_hours_id)

            if business_hours.is_active:
                raise ValidationError("Business hours is already active")

            self._validate_overlap(
                day_of_week=business_hours.day_of_week,
                opening_time=business_hours.opening_time,
                closing_time=business_hours.closing_time,
                exclude_id=business_hours.id,
            )

            business_hours.activate()

            business_hours = self.repository.update(business_hours)

            self.db.commit()

            return business_hours

        except Exception:
            self.db.rollback()
            raise

    def deactivate(self, business_hours_id: UUID) -> BusinessHours:
        try:
            self.repository.acquire_write_lock()

            business_hours = self.get_by_id(business_hours_id)

            if not business_hours.is_active:
                raise ValidationError("Business hours is already inactive")

            business_hours.deactivate()

            business_hours = self.repository.update(business_hours)

            self.db.commit()

            return business_hours

        except Exception:
            self.db.rollback()
            raise