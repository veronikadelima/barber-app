from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.identity.customers.model import Customer


class CustomerRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, customer: Customer) -> Customer:
        self.db.add(customer)
        self.db.flush()
        self.db.refresh(customer)

        return customer

    def get_by_id(
        self,
        customer_id: UUID,
        *,
        for_update: bool = False,
    ) -> Customer | None:
        statement = select(Customer).where(
            Customer.id == customer_id
        )

        if for_update:
            statement = (
                statement
                .with_for_update()
                .execution_options(populate_existing=True)
            )

        return self.db.scalar(statement)

    def get_by_email(
        self,
        email: str,
        *,
        for_update: bool = False,
    ) -> Customer | None:

        statement = select(Customer).where(
            Customer.email == email
        )

        if for_update:
            statement = (
                statement
                .with_for_update()
                .execution_options(populate_existing=True)
            )

        return self.db.scalar(statement)

    def get_by_phone_number(
        self, phone_number: str
    ) -> list[Customer]:
        statement = (
            select(Customer)
            .where(Customer.phone_number == phone_number)
            .order_by(Customer.name.asc())
        )

        return list(self.db.scalars(statement).all())

    def get_all(self) -> list[Customer]:
        statement = select(Customer).order_by(
            Customer.name.asc()
        )

        return list(self.db.scalars(statement).all())

    def get_active(self) -> list[Customer]:
        statement = (
            select(Customer)
            .where(Customer.is_active.is_(True))
            .order_by(Customer.name.asc())
        )

        return list(self.db.scalars(statement).all())

    def update(self, customer: Customer) -> Customer:
        self.db.flush()
        self.db.refresh(customer)

        return customer