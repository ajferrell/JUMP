from fastapi import Depends
from pymongo.errors import DuplicateKeyError

from app.database import get_database
from app.models.customer import CustomerRead


class DuplicateCustomerDataError(Exception):
    pass


class CustomerData:
    def __init__(self, collection):
        self._collection = collection

    async def add(self, customer: CustomerRead) -> CustomerRead:
        document = self._to_document(customer)
        try:
            await self._collection.insert_one(document)
        except DuplicateKeyError as error:
            raise DuplicateCustomerDataError from error
        return customer

    async def list(self) -> list[CustomerRead]:
        documents = await self._collection.find({}).to_list()
        return [self._from_document(document) for document in documents]

    async def get(self, customer_id: str) -> CustomerRead | None:
        document = await self._collection.find_one({"_id": customer_id})
        return self._from_document(document) if document is not None else None

    async def update(self, customer: CustomerRead) -> CustomerRead:
        document = self._to_document(customer)
        try:
            await self._collection.replace_one({"_id": customer.id}, document)
        except DuplicateKeyError as error:
            raise DuplicateCustomerDataError from error
        return customer

    async def email_exists(
        self,
        email: str,
        exclude_customer_id: str | None = None,
    ) -> bool:
        normalized_email = email.strip().lower()
        query: dict = {"email": normalized_email}
        if exclude_customer_id is not None:
            query["_id"] = {"$ne": exclude_customer_id}
        return await self._collection.find_one(query, {"_id": 1}) is not None

    @staticmethod
    def _to_document(customer: CustomerRead) -> dict:
        document = customer.model_dump()
        document["_id"] = document.pop("id")
        return document

    @staticmethod
    def _from_document(document: dict) -> CustomerRead:
        values = dict(document)
        values["id"] = values.pop("_id")
        return CustomerRead.model_validate(values)


def get_customer_data(database=Depends(get_database)) -> CustomerData:
    return CustomerData(database["customers"])
