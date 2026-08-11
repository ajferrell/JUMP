from datetime import datetime, timezone
from uuid import uuid4

from fastapi import Depends

from app.data.account_data import AccountData, get_account_data
from app.data.transaction_data import TransactionData, get_transaction_data
from app.logic.account_logic import AccountNotFoundError
from app.models.transaction import TransactionRead, TransferCreate


class TransferError(Exception):
    pass


class TransactionLogic:
    def __init__(self, accounts: AccountData, transactions: TransactionData):
        self._accounts = accounts
        self._transactions = transactions

    def transfer(self, payload: TransferCreate) -> TransactionRead:
        from_account_id = payload.from_account_id.strip().upper()
        to_account_id = payload.to_account_id.strip().upper()

        if from_account_id == to_account_id:
            raise TransferError("Cannot transfer to the same account.")

        from_account = self._accounts.get(from_account_id)
        to_account = self._accounts.get(to_account_id)
        if from_account is None or to_account is None:
            raise AccountNotFoundError("One or both accounts were not found.")
        if not from_account.is_active or not to_account.is_active:
            raise TransferError("Both accounts must be active.")
        if from_account.balance < payload.amount:
            raise TransferError("Insufficient funds.")

        self._accounts.update(
            from_account.model_copy(
                update={"balance": from_account.balance - payload.amount}
            )
        )
        self._accounts.update(
            to_account.model_copy(update={"balance": to_account.balance + payload.amount})
        )

        transaction = TransactionRead(
            id=f"TXN-{uuid4().hex[:8].upper()}",
            type="TRANSFER",
            from_account_id=from_account_id,
            to_account_id=to_account_id,
            amount=payload.amount,
            created_at=datetime.now(timezone.utc),
        )
        return self._transactions.add(transaction)

    def list_transactions(
        self,
        start_date=None,
        transaction_type: str | None = None,
    ) -> list[TransactionRead]:
        return self._transactions.list(
            start_date=start_date,
            transaction_type=transaction_type,
        )


def get_transaction_logic(
    accounts: AccountData = Depends(get_account_data),
    transactions: TransactionData = Depends(get_transaction_data),
) -> TransactionLogic:
    return TransactionLogic(accounts, transactions)
