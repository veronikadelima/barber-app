from datetime import date, datetime, time, timedelta, timezone
from uuid import UUID
from zoneinfo import ZoneInfo

from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import NotFoundError, ValidationError

from app.catalog.services.model import Service
from app.catalog.services.repository import ServiceRepository

from app.scheduling.business_hours.model import BusinessHours
from app.scheduling.business_hours.repository import BusinessHoursRepository
from app.scheduling.appointments.model import Appointment
from app.scheduling.appointments.repository import AppointmentRepository

from app.scheduling.availability.schema import (
    AvailabilitySlot,
    AvailabilityResponse,
)


class AvailabilityService:

    INTERVAL_MINUTES = 10

    def __init__(self, db: Session) -> None:
        self.service_repository = ServiceRepository(db)
        self.business_hours_repository = BusinessHoursRepository(db)
        self.appointment_repository = AppointmentRepository(db)

        self.business_timezone = ZoneInfo(
            settings.BUSINESS_TIMEZONE
        )

    def _validate_service(self, service_id: UUID) -> Service:
        service = self.service_repository.get_by_id(service_id)

        if service is None:
            raise NotFoundError("Service not found")

        if not service.is_active:
            raise ValidationError("Service is inactive")

        return service

    def _get_day_bounds(
        self,
        target_date: date,
    ) -> tuple[datetime, datetime]:

        start_at = datetime.combine(
            target_date,
            time.min,
            tzinfo=self.business_timezone,
        )

        end_at = datetime.combine(
            target_date + timedelta(days=1),
            time.min,
            tzinfo=self.business_timezone,
        )

        return (
            start_at.astimezone(timezone.utc),
            end_at.astimezone(timezone.utc),
        )

    def _has_overlap(
        self,
        start_at: datetime,
        end_at: datetime,
        appointments: list[Appointment],
    ) -> bool:

        return any(
            appointment.start_at < end_at
            and appointment.end_at > start_at
            for appointment in appointments
        )

    def _generate_slots(
        self,
        target_date: date,
        period: BusinessHours,
        duration_minutes: int,
        appointments: list[Appointment],
        now: datetime,
    ) -> list[AvailabilitySlot]:

        slots: list[AvailabilitySlot] = []

        opening_at = datetime.combine(
            target_date,
            period.opening_time,
            tzinfo=self.business_timezone,
        ).astimezone(timezone.utc)

        closing_at = datetime.combine(
            target_date,
            period.closing_time,
            tzinfo=self.business_timezone,
        ).astimezone(timezone.utc)

        available_minutes = (
            closing_at - opening_at
        ).total_seconds() / 60

        if duration_minutes > available_minutes:
            return slots

        duration = timedelta(minutes=duration_minutes)

        interval = timedelta(
            minutes=self.INTERVAL_MINUTES
        )

        candidate_start = opening_at

        while candidate_start <= closing_at - duration:

            candidate_end = candidate_start + duration

            if (
                candidate_start > now
                and not self._has_overlap(
                    candidate_start,
                    candidate_end,
                    appointments,
                )
            ):
                slots.append(
                    AvailabilitySlot(
                        start_at=candidate_start.astimezone(
                            self.business_timezone
                        ),
                        end_at=candidate_end.astimezone(
                            self.business_timezone
                        ),
                    )
                )

            candidate_start += interval

        return slots

    def get_availability(
        self,
        service_id: UUID,
        target_date: date,
    ) -> AvailabilityResponse:

        service = self._validate_service(service_id)

        if target_date == date.max:
            raise ValidationError("Date exceeds supported range")

        response = AvailabilityResponse(
            service_id=service.id,
            date=target_date,
            duration_minutes=service.duration_minutes,
            interval_minutes=self.INTERVAL_MINUTES,
            timezone=settings.BUSINESS_TIMEZONE,
            slots=[],
        )

        now = datetime.now(timezone.utc)

        local_today = now.astimezone(
            self.business_timezone
        ).date()

        if target_date < local_today:
            return response

        periods = (
            self.business_hours_repository.get_active_by_day(
                target_date.weekday()
            )
        )

        if not periods:
            return response

        day_start, day_end = self._get_day_bounds(
            target_date
        )

        appointments = self.appointment_repository.get_overlapping(
            day_start,
            day_end,
        )

        for period in periods:

            slots = self._generate_slots(
                target_date=target_date,
                period=period,
                duration_minutes=service.duration_minutes,
                appointments=appointments,
                now=now,
            )

            response.slots.extend(slots)

        response.slots.sort(
            key=lambda slot: slot.start_at
        )

        return response