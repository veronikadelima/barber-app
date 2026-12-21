from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import select, text
from sqlalchemy.orm import Session

from app.identity.customers.model import Customer
from app.scheduling.appointments.model import (
    Appointment,
    AppointmentStatus,
)
from app.scheduling.business_hours.repository import (
    BusinessHoursRepository,
)


class AppointmentRepository:

    LOCK_KEY = BusinessHoursRepository.LOCK_KEY

    def __init__(self, db: Session) -> None:
        self.db = db

    def acquire_write_lock(self) -> None:
        self.db.execute(
            text("SELECT pg_advisory_xact_lock(:lock_key)"),
            {"lock_key": self.LOCK_KEY},
        )

    def create(self, appointment: Appointment) -> Appointment:
        self.db.add(appointment)
        self.db.flush()
        self.db.refresh(appointment)

        return appointment

    def get_by_id(self, appointment_id: UUID) -> Appointment | None:
        statement = select(Appointment).where(
            Appointment.id == appointment_id
        )

        return self.db.scalar(statement)

    def get_all(self) -> list[Appointment]:
        statement = select(Appointment).order_by(
            Appointment.start_at.asc()
        )

        return list(self.db.scalars(statement).all())

    def get_future(
    self,
    customer_id: UUID | None = None,
    start_at: datetime | None = None,
    end_at: datetime | None = None,
    ) -> list[Appointment]:
        statement = select(Appointment).where(
            Appointment.start_at >= datetime.now(timezone.utc),
            Appointment.status == AppointmentStatus.SCHEDULED,
        )

        if customer_id is not None:
            statement = statement.where(
                Appointment.customer_id == customer_id
            )

        if start_at is not None:
            statement = statement.where(
                Appointment.start_at >= start_at
            )

        if end_at is not None:
            statement = statement.where(
                Appointment.start_at < end_at
            )

        statement = statement.order_by(
            Appointment.start_at.asc()
        )

        return list(self.db.scalars(statement).all())

    def get_by_customer(
        self,
        customer_id: UUID,
    ) -> list[Appointment]:
        statement = (
            select(Appointment)
            .where(Appointment.customer_id == customer_id)
            .order_by(Appointment.start_at.asc())
        )

        return list(self.db.scalars(statement).all())

    def get_by_period(
        self,
        start_at: datetime,
        end_at: datetime,
    ) -> list[Appointment]:
        statement = (
            select(Appointment)
            .where(
                Appointment.start_at < end_at,
                Appointment.end_at > start_at,
            )
            .order_by(Appointment.start_at.asc())
        )

        return list(self.db.scalars(statement).all())

    def get_by_phone_and_start_at(
        self,
        phone_number: str,
        start_at: datetime,
        *,
        email: str | None = None,
    ) -> Appointment | None:
        statement = (
            select(Appointment)
            .join(
                Customer,
                Customer.id == Appointment.customer_id,
            )
            .where(
                Customer.phone_number == phone_number,
                Appointment.start_at == start_at,
                Appointment.status == AppointmentStatus.SCHEDULED,
            )
            .with_for_update(of=Customer)
            .execution_options(populate_existing=True)
        )

        if email is not None:
            statement = statement.where(Customer.email == email)
        return self.db.execute(statement).scalar_one_or_none()

    def get_overlapping(
        self,
        start_at: datetime,
        end_at: datetime,
        exclude_id: UUID | None = None,
    ) -> list[Appointment]:
        statement = select(Appointment).where(
            Appointment.status != AppointmentStatus.CANCELLED,
            Appointment.start_at < end_at,
            Appointment.end_at > start_at,
        )

        if exclude_id is not None:
            statement = statement.where(
                Appointment.id != exclude_id
            )

        statement = statement.order_by(
            Appointment.start_at.asc()
        )

        return list(self.db.scalars(statement).all())

    def update(self, appointment: Appointment) -> Appointment:
        self.db.flush()
        self.db.refresh(appointment)

        return appointment
