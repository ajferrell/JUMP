from datetime import datetime, timezone
from uuid import uuid4

from fastapi import Depends

from app.data.customer_data import (
    CustomerData,
    DuplicateCustomerDataError,
    get_customer_data,
)
from app.models.customer import CustomerCreate, CustomerRead, CustomerUpdate


class CustomerNotFoundError(Exception):
    pass


class DuplicateCustomerError(Exception):
    pass


class CustomerLogic:
    def __init__(self, data: CustomerData):
        self._data = data

    async def create_customer(self, payload: CustomerCreate) -> CustomerRead:
        name = payload.name.strip()
        email = payload.email.strip().lower()

        if not name:
            raise ValueError("Customer name is required.")
        if "@" not in email:
            raise ValueError("Customer email must be valid.")
        if await self._data.email_exists(email):
            raise DuplicateCustomerError("A customer with this email already exists.")

        customer = CustomerRead(
            id=f"CUST-{uuid4().hex[:8].upper()}",
            name=name,
            email=email,
            is_active=True,
            created_at=datetime.now(timezone.utc),
        )
        try:
            return await self._data.add(customer)
        except DuplicateCustomerDataError as error:
            raise DuplicateCustomerError(
                "A customer with this email already exists."
            ) from error

    async def list_customers(self) -> list[CustomerRead]:
        return await self._data.list()

    async def get_customer(self, customer_id: str) -> CustomerRead:
        customer = await self._data.get(customer_id.strip().upper())
        if customer is None:
            raise CustomerNotFoundError("Customer not found.")
        return customer

    async def update_customer(
        self,
        customer_id: str,
        payload: CustomerUpdate,
    ) -> CustomerRead:
        customer = await self.get_customer(customer_id)
        name = payload.name.strip()
        email = payload.email.strip().lower()

        if not name:
            raise ValueError("Customer name is required.")
        if "@" not in email:
            raise ValueError("Customer email must be valid.")
        if await self._data.email_exists(email, exclude_customer_id=customer.id):
            raise DuplicateCustomerError("A customer with this email already exists.")

        updated_customer = customer.model_copy(update={"name": name, "email": email})
        try:
            return await self._data.update(updated_customer)
        except DuplicateCustomerDataError as error:
            raise DuplicateCustomerError(
                "A customer with this email already exists."
            ) from error

    async def deactivate_customer(self, customer_id: str) -> CustomerRead:
        customer = await self.get_customer(customer_id)
        deactivated_customer = customer.model_copy(update={"is_active": False})
        return await self._data.update(deactivated_customer)


def get_customer_logic(data: CustomerData = Depends(get_customer_data)) -> CustomerLogic:
    return CustomerLogic(data)
