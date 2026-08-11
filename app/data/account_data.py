from decimal import Decimal

from app.models.account import AccountRead


class AccountData:
    def __init__(self):
        self._accounts: dict[str, AccountRead] = {}

    def add(self, account: AccountRead) -> AccountRead:
        self._accounts[account.id] = account
        return account

    def list(
        self,
        branch_id: str | None = None,
        min_balance: Decimal | None = None,
    ) -> list[AccountRead]:
        accounts = list(self._accounts.values())

        if branch_id is not None:
            normalized_branch_id = branch_id.strip().upper()
            accounts = [
                account
                for account in accounts
                if account.branch_id.strip().upper() == normalized_branch_id
            ]

        if min_balance is not None:
            accounts = [
                account
                for account in accounts
                if account.balance >= min_balance
            ]

        return accounts

    def get(self, account_id: str) -> AccountRead | None:
        return self._accounts.get(account_id)

    def update(self, account: AccountRead) -> AccountRead:
        self._accounts[account.id] = account
        return account


account_data = AccountData()


def get_account_data() -> AccountData:
    return account_data
