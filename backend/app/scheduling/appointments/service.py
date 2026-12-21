from datetime import date, datetime, time, timedelta, timezone
from uuid import UUID
from zoneinfo import ZoneInfo

from sqlalchemy.exc import IntegrityError

from app.core.config import settings
from app.core.exceptions import (
    ConflictError,
    NotFoundError,
    ValidationError,
)

from app.catalog.services.model import Service
from app.catalog.services.repository import ServiceRepository

from app.identity.customers.model import Customer
from app.identity.customers.repository import CustomerRepository
from app.identity.customers.schema import CustomerCreate

from app.scheduling.business_hours.repository import (
    BusinessHoursRepository,
)

from app.scheduling.appointments.model import (
    Appointment,
    AppointmentSource,
    AppointmentStatus,
)
from app.scheduling.appointments.repository import AppointmentRepository
from app.scheduling.appointments.schema import (
    AppointmentCreate,
    AppointmentBooking,
)


class AppointmentService:

    def __init__(
        self,
        repository: AppointmentRepository,
    ) -> None:
        self.repository = repository
        self.db = repository.db

        self.customer_repository = CustomerRepository(self.db)
        self.service_repository = ServiceRepository(self.db)
        self.business_hours_repository = BusinessHoursRepository(self.db)

        self.business_timezone = ZoneInfo(settings.BUSINESS_TIMEZONE)

    def _create_appointment(
        self,
        customer: Customer,
        service_id: UUID,
        start_at: datetime,
        notes: str | None,
        source: AppointmentSource,
    ) -> Appointment:

        service = self._validate_service(service_id)

        start_at = self._validate_start_at(start_at)

        end_at = self._validate_business_hours(
            start_at,
            service.duration_minutes,
        )

        self._validate_overlap(start_at, end_at)

        appointment = Appointment(
            customer_id=customer.id,
            service_id=service.id,
            start_at=start_at,
            end_at=end_at,
            duration_minutes=service.duration_minutes,
            price=service.price,
            status=AppointmentStatus.SCHEDULED,
            source=source,
            notes=notes,
        )

        return self.repository.create(appointment)

    def _get_or_create_customer(
        self,
        data: CustomerCreate,
    ) -> Customer:

        customer = self.customer_repository.get_by_email(
            data.email,
            for_update=True,
        )

        if customer is not None:

            if not customer.is_active:
                raise ValidationError("Customer is inactive")

            if (
                data.phone_number is not None
                and data.phone_number != customer.phone_number
            ):
                raise ConflictError(
                    "Customer phone number does not match"
                )

            return customer

        customer = Customer(
            name=data.name,
            email=data.email,
            phone_number=data.phone_number,
        )

        return self.customer_repository.create(customer)

    def _validate_customer(self, customer_id: UUID) -> Customer:
        customer = self.customer_repository.get_by_id(
            customer_id,
            for_update=True,
        )

        if customer is None:
            raise NotFoundError("Customer not found")

        if not customer.is_active:
            raise ValidationError("Customer is inactive")

        return customer

    def _validate_service(self, service_id: UUID) -> Service:
        service = self.service_repository.get_by_id(
            service_id,
            for_update=True,
        )

        if service is None:
            raise NotFoundError("Service not found")

        if not service.is_active:
            raise ValidationError("Service is inactive")

        return service

    def _validate_start_at(self, start_at: datetime) -> datetime:
        if start_at.tzinfo is None or start_at.utcoffset() is None:
            raise ValidationError("Start time must contain timezone information")

        start_at = start_at.astimezone(timezone.utc)

        if start_at <= datetime.now(timezone.utc):
            raise ValidationError("Appointment must be scheduled in the future")

        return start_at     

    def _validate_business_hours(
    self,
    start_at: datetime,
    duration_minutes: int,
    ) -> datetime:
        local_start = start_at.astimezone(self.business_timezone)

        periods = self.business_hours_repository.get_active_by_day(
            local_start.weekday()
        )

        if not periods:
            raise ValidationError("Business is closed on this day")

        for period in periods:
            opening_at = datetime.combine(
                local_start.date(),
                period.opening_time,
                tzinfo=self.business_timezone,
            ).astimezone(timezone.utc)

            closing_at = datetime.combine(
                local_start.date(),
                period.closing_time,
                tzinfo=self.business_timezone,
            ).astimezone(timezone.utc)

            if not opening_at <= start_at < closing_at:
                continue

            available_minutes = (
                closing_at - start_at
            ).total_seconds() / 60

            if duration_minutes <= available_minutes:
                return start_at + timedelta(minutes=duration_minutes)

        raise ValidationError(
            "Appointment must fit within business hours"
        )

    def _validate_overlap(
        self,
        start_at: datetime,
        end_at: datetime,
    ) -> None:
        overlapping = self.repository.get_overlapping(
            start_at,
            end_at,
        )

        if overlapping:
            raise ConflictError(
                "Appointment overlaps with an existing appointment"
            )

    def book(
        self,
        data: AppointmentBooking,
        source: AppointmentSource = AppointmentSource.MANUAL,
    ) -> Appointment:

        try:
            self.repository.acquire_write_lock()

            customer = self._get_or_create_customer(
                data.customer
            )

            appointment = self._create_appointment(
                customer=customer,
                service_id=data.service_id,
                start_at=data.start_at,
                notes=data.notes,
                source=source,
            )

            self.db.commit()

            return appointment

        except IntegrityError as exc:
            self.db.rollback()

            if getattr(exc.orig, "sqlstate", None) == "23505":
                raise ConflictError(
                    "Booking conflicts with an existing record"
                ) from exc

            raise

        except Exception:
            self.db.rollback()
            raise

    def create(
        self,
        data: AppointmentCreate,
        source: AppointmentSource = AppointmentSource.MANUAL,
    ) -> Appointment:

        try:
            self.repository.acquire_write_lock()

            customer = self._validate_customer(
                data.customer_id
            )

            appointment = self._create_appointment(
                customer=customer,
                service_id=data.service_id,
                start_at=data.start_at,
                notes=data.notes,
                source=source,
            )

            self.db.commit()

            return appointment

        except Exception:
            self.db.rollback()
            raise

    def get_by_id(self, appointment_id: UUID) -> Appointment:
        appointment = self.repository.get_by_id(appointment_id)

        if appointment is None:
            raise NotFoundError("Appointment not found")

        return appointment        

    def get_all(self) -> list[Appointment]:
        return self.repository.get_all()

    def get_future(
        self,
        customer_id: UUID | None = None,
        appointment_date: date | None = None,
    ) -> list[Appointment]:
        start_at = None
        end_at = None

        if appointment_date is not None:
            start_at = datetime.combine(
                appointment_date,
                time.min,
                tzinfo=self.business_timezone,
            ).astimezone(timezone.utc)

            end_at = datetime.combine(
                appointment_date + timedelta(days=1),
                time.min,
                tzinfo=self.business_timezone,
            ).astimezone(timezone.utc)

        return self.repository.get_future(
            customer_id=customer_id,
            start_at=start_at,
            end_at=end_at,
        )

    def _cancel_appointment(
    self,
    appointment: Appointment,
    ) -> Appointment:
        if appointment.status != AppointmentStatus.SCHEDULED:
            raise ValidationError(
                "Only scheduled appointments can be cancelled"
            )

        if appointment.start_at <= datetime.now(timezone.utc):
            raise ValidationError(
                "Past or started appointments cannot be cancelled"
            )

        appointment.cancel()

        return self.repository.update(appointment)

    def cancel(self, appointment_id: UUID) -> Appointment:
        try:
            self.repository.acquire_write_lock()

            appointment = self.get_by_id(appointment_id)

            appointment = self._cancel_appointment(appointment)

            self.db.commit()

            return appointment

        except Exception:
            self.db.rollback()
            raise

    def get_future_by_contact(self, email: str, phone_number: str) -> list[Appointment]:
        customer = self.customer_repository.get_by_email(email)
        if customer is None or customer.phone_number != phone_number:
            return []
        return self.get_future(customer_id=customer.id)

    def cancel_by_phone(
        self,
        phone_number: str,
        start_at: datetime,
        *,
        email: str | None = None,
    ) -> Appointment:
        try:
            self.repository.acquire_write_lock()

            start_at = self._validate_start_at(start_at)

            appointment = self.repository.get_by_phone_and_start_at(
                phone_number,
                start_at,
                email=email,
            )

            if appointment is None:
                raise NotFoundError("Appointment not found")

            appointment = self._cancel_appointment(appointment)

            self.db.commit()

            return appointment

        except Exception:
            self.db.rollback()
            raise
