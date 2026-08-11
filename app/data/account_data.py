from decimal import Decimal

from fastapi import Depends

from app.data.money import from_cents, to_cents
from app.database import get_database
from app.models.account import AccountRead


class AccountData:
    def __init__(self, collection):
        self._collection = collection

    async def add(self, account: AccountRead) -> AccountRead:
        await self._collection.insert_one(self._to_document(account))
        return account

    async def list(
        self,
        branch_id: str | None = None,
        min_balance: Decimal | None = None,
    ) -> list[AccountRead]:
        query: dict = {}
        if branch_id is not None:
            query["branch_id"] = branch_id.strip().upper()
        if min_balance is not None:
            query["balance_cents"] = {"$gte": to_cents(min_balance)}

        documents = await self._collection.find(query).to_list()
        return [self._from_document(document) for document in documents]

    async def get(self, account_id: str) -> AccountRead | None:
        document = await self._collection.find_one({"_id": account_id})
        return self._from_document(document) if document is not None else None

    async def update(self, account: AccountRead) -> AccountRead:
        document = self._to_document(account)
        await self._collection.replace_one({"_id": account.id}, document)
        return account

    @staticmethod
    def _to_document(account: AccountRead) -> dict:
        return {
            "_id": account.id,
            "customer_id": account.customer_id,
            "branch_id": account.branch_id,
            "balance_cents": to_cents(account.balance),
            "is_active": account.is_active,
        }

    @staticmethod
    def _from_document(document: dict) -> AccountRead:
        return AccountRead(
            id=document["_id"],
            customer_id=document["customer_id"],
            branch_id=document["branch_id"],
            balance=from_cents(document["balance_cents"]),
            is_active=document["is_active"],
        )


def get_account_data(database=Depends(get_database)) -> AccountData:
    return AccountData(database["accounts"])
