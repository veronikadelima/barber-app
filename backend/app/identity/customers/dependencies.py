from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.identity.customers.repository import CustomerRepository
from app.identity.customers.service import CustomerService


def get_customer_service(
    db: Session = Depends(get_db),
) -> CustomerService:
    repository = CustomerRepository(db)

    return CustomerService(repository)