from decimal import Decimal
from uuid import uuid4

from fastapi import Depends

from app.data.account_data import AccountData, get_account_data
from app.data.customer_data import CustomerData, get_customer_data
from app.models.account import AccountCreate, AccountRead


class AccountNotFoundError(Exception):
    pass


class AccountLogic:
    def __init__(self, accounts: AccountData, customers: CustomerData):
        self._accounts = accounts
        self._customers = customers

    def create_account(self, payload: AccountCreate) -> AccountRead:
        customer_id = payload.customer_id.strip().upper()
        branch_id = payload.branch_id.strip().upper()

        if self._customers.get(customer_id) is None:
            raise ValueError("Customer does not exist.")
        if not branch_id:
            raise ValueError("Branch id is required.")

        account = AccountRead(
            id=f"ACCT-{uuid4().hex[:8].upper()}",
            customer_id=customer_id,
            branch_id=branch_id,
            balance=payload.opening_balance,
            is_active=True,
        )
        return self._accounts.add(account)

    def list_accounts(
        self,
        branch_id: str | None = None,
        min_balance: Decimal | None = None,
    ) -> list[AccountRead]:
        return self._accounts.list(branch_id=branch_id, min_balance=min_balance)

    def get_account(self, account_id: str) -> AccountRead:
        account = self._accounts.get(account_id.strip().upper())
        if account is None:
            raise AccountNotFoundError("Account not found.")
        return account

    def update_balance(self, account: AccountRead, balance: Decimal) -> AccountRead:
        updated_account = account.model_copy(update={"balance": balance})
        return self._accounts.update(updated_account)


def get_account_logic(
    accounts: AccountData = Depends(get_account_data),
    customers: CustomerData = Depends(get_customer_data),
) -> AccountLogic:
    return AccountLogic(accounts, customers)
