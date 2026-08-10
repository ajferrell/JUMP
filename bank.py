from accounts import CheckingAccount, SavingsAccount


class Customer:
    _next_id = 2000

    def __init__(self, name):
        self._customer_id = self._new_customer_id()
        self._name = name.strip()
        self._accounts = []

        if not self._name:
            raise ValueError("Customer name cannot be blank.")

    @classmethod
    def _new_customer_id(cls):
        Customer._next_id += 1
        return f"CUST-{Customer._next_id}"

    @property
    def customer_id(self):
        return self._customer_id

    @property
    def name(self):
        return self._name

    @property
    def accounts(self):
        return list(self._accounts)

    def add_account(self, account):
        self._accounts.append(account)


class Bank:
    def __init__(self, name):
        self._name = name
        self._customers = {}
        self._accounts = {}

    @property
    def name(self):
        return self._name

    @property
    def accounts(self):
        return list(self._accounts.values())

    def create_account(self, customer_name, account_type, opening_balance):
        customer = self._find_or_create_customer(customer_name)

        if account_type.lower() in ("checking", "c"):
            account = CheckingAccount(customer.name, opening_balance)
        elif account_type.lower() in ("savings", "s"):
            account = SavingsAccount(customer.name, opening_balance)
        else:
            raise ValueError("Account type must be checking or savings.")

        customer.add_account(account)
        self._accounts[account.account_number] = account
        return account

    def find_account(self, account_number):
        return self._accounts.get(account_number.strip().upper())

    def transfer(self, from_number, to_number, amount):
        from_account = self.find_account(from_number)
        to_account = self.find_account(to_number)

        if from_account is None or to_account is None:
            return False
        if from_account.account_number == to_account.account_number:
            raise ValueError("Cannot transfer to the same account.")
        if not from_account.withdraw(amount):
            return False

        to_account.deposit(amount)
        return True

    def _find_or_create_customer(self, name):
        key = name.strip().lower()
        if key not in self._customers:
            self._customers[key] = Customer(name)
        return self._customers[key]
