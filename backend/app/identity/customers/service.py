from uuid import UUID

from sqlalchemy.exc import IntegrityError

from app.core.exceptions import (
    ConflictError,
    NotFoundError,
    ValidationError,
)
from app.identity.customers.model import Customer
from app.identity.customers.repository import CustomerRepository
from app.identity.customers.schema import CustomerCreate, CustomerUpdate


class CustomerService:
    def __init__(self, repository: CustomerRepository) -> None:
        self.repository = repository
        self.db = repository.db

    def create(self, data: CustomerCreate) -> Customer:
        existing_customer = self.repository.get_by_email(data.email)

        if existing_customer is not None:
            raise ConflictError("Email already registered")

        customer = Customer(**data.model_dump())

        try:
            customer = self.repository.create(customer)
            self.db.commit()

            return customer

        except IntegrityError as exc:
            self.db.rollback()
            raise ConflictError("Customer data conflict") from exc

    def get_by_id(self, customer_id: UUID) -> Customer:
        customer = self.repository.get_by_id(customer_id)

        if customer is None:
            raise NotFoundError("Customer not found")

        return customer

    def get_all(self) -> list[Customer]:
        return self.repository.get_all()

    def get_active(self) -> list[Customer]:
        return self.repository.get_active()

    def update(
        self,
        customer_id: UUID,
        data: CustomerUpdate,
    ) -> Customer:
        customer = self.get_by_id(customer_id)

        update_data = data.model_dump(exclude_unset=True)

        if "email" in update_data:
            existing_customer = self.repository.get_by_email(
                update_data["email"]
            )

            if (
                existing_customer is not None
                and existing_customer.id != customer.id
            ):
                raise ConflictError("Email already registered")

        for field, value in update_data.items():
            setattr(customer, field, value)

        try:
            customer = self.repository.update(customer)
            self.db.commit()

            return customer

        except IntegrityError as exc:
            self.db.rollback()
            raise ConflictError("Customer data conflict") from exc

    def activate(self, customer_id: UUID) -> Customer:
        customer = self.get_by_id(customer_id)

        if customer.is_active:
            raise ValidationError("Customer is already active")

        customer.activate()

        customer = self.repository.update(customer)
        self.db.commit()

        return customer

    def deactivate(self, customer_id: UUID) -> Customer:
        customer = self.get_by_id(customer_id)

        if not customer.is_active:
            raise ValidationError("Customer is already inactive")

        customer.deactivate()

        customer = self.repository.update(customer)
        self.db.commit()

        return customer