from app.models.customer import CustomerRead


class CustomerData:
    def __init__(self):
        self._customers: dict[str, CustomerRead] = {}

    def add(self, customer: CustomerRead) -> CustomerRead:
        self._customers[customer.id] = customer
        return customer

    def list(self) -> list[CustomerRead]:
        return list(self._customers.values())

    def get(self, customer_id: str) -> CustomerRead | None:
        return self._customers.get(customer_id)

    def update(self, customer: CustomerRead) -> CustomerRead:
        self._customers[customer.id] = customer
        return customer

    def email_exists(self, email: str, exclude_customer_id: str | None = None) -> bool:
        normalized_email = email.strip().lower()
        return any(
            customer.email.strip().lower() == normalized_email
            and customer.id != exclude_customer_id
            for customer in self._customers.values()
        )


customer_data = CustomerData()


def get_customer_data() -> CustomerData:
    return customer_data
