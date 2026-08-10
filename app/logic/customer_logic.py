from datetime import datetime, timezone
from uuid import uuid4

from fastapi import Depends

from app.data.customer_data import CustomerData, get_customer_data
from app.models.customer import CustomerCreate, CustomerRead


class CustomerNotFoundError(Exception):
    pass


class DuplicateCustomerError(Exception):
    pass


class CustomerLogic:
    def __init__(self, data: CustomerData):
        self._data = data

    def create_customer(self, payload: CustomerCreate) -> CustomerRead:
        name = payload.name.strip()
        email = payload.email.strip().lower()

        if not name:
            raise ValueError("Customer name is required.")
        if "@" not in email:
            raise ValueError("Customer email must be valid.")
        if self._data.email_exists(email):
            raise DuplicateCustomerError("A customer with this email already exists.")

        customer = CustomerRead(
            id=f"CUST-{uuid4().hex[:8].upper()}",
            name=name,
            email=email,
            is_active=True,
            created_at=datetime.now(timezone.utc),
        )
        return self._data.add(customer)

    def get_customer(self, customer_id: str) -> CustomerRead:
        customer = self._data.get(customer_id.strip().upper())
        if customer is None:
            raise CustomerNotFoundError("Customer not found.")
        return customer


def get_customer_logic(data: CustomerData = Depends(get_customer_data)) -> CustomerLogic:
    return CustomerLogic(data)
