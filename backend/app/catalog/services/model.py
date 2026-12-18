from decimal import Decimal

from sqlalchemy import Boolean, CheckConstraint, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base
from app.shared.mixins import UUIDMixin, TimestampMixin


class Service(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "services"

    __table_args__ = (
        CheckConstraint(
            "duration_minutes > 0",
            name="ck_services_duration_positive",
        ),
        CheckConstraint(
            "price >= 0",
            name="ck_services_price_non_negative",
        ),
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    duration_minutes: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    def activate(self) -> None:
        self.is_active = True

    def deactivate(self) -> None:
        self.is_active = False