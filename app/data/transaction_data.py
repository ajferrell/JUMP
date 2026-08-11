from datetime import date, datetime, time, timezone

from fastapi import Depends

from app.data.money import from_cents, to_cents
from app.database import get_database
from app.models.transaction import TransactionRead


class TransactionData:
    def __init__(self, collection):
        self._collection = collection

    async def add(self, transaction: TransactionRead) -> TransactionRead:
        await self._collection.insert_one(self._to_document(transaction))
        return transaction

    async def list(
        self,
        start_date: date | None = None,
        transaction_type: str | None = None,
    ) -> list[TransactionRead]:
        query: dict = {}
        if start_date is not None:
            query["created_at"] = {
                "$gte": datetime.combine(start_date, time.min, tzinfo=timezone.utc)
            }
        if transaction_type is not None:
            query["type"] = transaction_type.strip().upper()

        documents = await self._collection.find(query).to_list()
        return [self._from_document(document) for document in documents]

    @staticmethod
    def _to_document(transaction: TransactionRead) -> dict:
        return {
            "_id": transaction.id,
            "type": transaction.type,
            "from_account_id": transaction.from_account_id,
            "to_account_id": transaction.to_account_id,
            "amount_cents": to_cents(transaction.amount),
            "created_at": transaction.created_at,
        }

    @staticmethod
    def _from_document(document: dict) -> TransactionRead:
        return TransactionRead(
            id=document["_id"],
            type=document["type"],
            from_account_id=document["from_account_id"],
            to_account_id=document["to_account_id"],
            amount=from_cents(document["amount_cents"]),
            created_at=document["created_at"],
        )


def get_transaction_data(database=Depends(get_database)) -> TransactionData:
    return TransactionData(database["transactions"])
