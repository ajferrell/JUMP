from datetime import date

from app.models.transaction import TransactionRead


class TransactionData:
    def __init__(self):
        self._transactions: dict[str, TransactionRead] = {}

    def add(self, transaction: TransactionRead) -> TransactionRead:
        self._transactions[transaction.id] = transaction
        return transaction

    def list(
        self,
        start_date: date | None = None,
        transaction_type: str | None = None,
    ) -> list[TransactionRead]:
        transactions = list(self._transactions.values())

        if start_date is not None:
            transactions = [
                transaction
                for transaction in transactions
                if transaction.created_at.date() >= start_date
            ]

        if transaction_type is not None:
            normalized_type = transaction_type.strip().upper()
            transactions = [
                transaction
                for transaction in transactions
                if transaction.type.upper() == normalized_type
            ]

        return transactions


transaction_data = TransactionData()


def get_transaction_data() -> TransactionData:
    return transaction_data
