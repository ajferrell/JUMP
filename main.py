from decimal import Decimal, InvalidOperation

from accounts import CENT, dollars
from bank import Bank


class Main:
    @staticmethod
    def main():
        bank = Bank("JUMP Bank")
        print(f"Welcome to {bank.name}")

        while True:
            print_menu()
            choice = input("Choose an option: ").strip()

            match choice:
                case "1":
                    create_account(bank)
                case "2":
                    list_accounts(bank)
                case "3":
                    account_details(bank)
                case "4":
                    deposit(bank)
                case "5":
                    withdraw(bank)
                case "6":
                    transfer(bank)
                case "7":
                    transaction_history(bank)
                case "0":
                    print("Thanks for banking with us.")
                    break
                case _:
                    print("Choose a valid option.")


def print_menu():
    print("\n1. Create account")
    print("2. See all accounts")
    print("3. View account details")
    print("4. Deposit")
    print("5. Withdraw")
    print("6. Transfer")
    print("7. View transaction history")
    print("0. Exit")


def create_account(bank):
    name = input("Customer name: ")
    kind = input("Account type (checking/savings): ")
    opening_balance = read_money("Opening balance: ", allow_zero=True)

    try:
        account = bank.create_account(name, kind, opening_balance)
        print(f"Created {account.details()}")
    except ValueError as error:
        print(error)


def list_accounts(bank):
    if not bank.accounts:
        print("No accounts yet.")
        return

    for account in bank.accounts:
        print(account.details())


def account_details(bank):
    account = ask_for_account(bank)
    if account:
        print(account.details())


def deposit(bank):
    account = ask_for_account(bank)
    if not account:
        return

    amount = read_money("Deposit amount: ")
    account.deposit(amount)
    print(f"New balance: {dollars(account.balance)}")


def withdraw(bank):
    account = ask_for_account(bank)
    if not account:
        return

    amount = read_money("Withdrawal amount: ")
    if account.withdraw(amount):
        print(f"New balance: {dollars(account.balance)}")
    else:
        print("Withdrawal denied.")


def transfer(bank):
    from_number = input("From account number: ")
    to_number = input("To account number: ")
    amount = read_money("Transfer amount: ")

    try:
        print("Transfer complete." if bank.transfer(from_number, to_number, amount) else "Transfer failed.")
    except ValueError as error:
        print(error)


def transaction_history(bank):
    account = ask_for_account(bank)
    if account:
        print(account.history())


def ask_for_account(bank):
    account = bank.find_account(input("Account number: "))
    if account is None:
        print("Account not found.")
    return account


def read_money(prompt, allow_zero=False):
    while True:
        try:
            amount = Decimal(input(prompt).replace("$", "").replace(",", "")).quantize(CENT)
        except InvalidOperation:
            print("Enter a valid dollar amount.")
            continue

        if amount > 0 or (allow_zero and amount == 0):
            return amount
        print("Amount must be greater than zero.")


if __name__ == "__main__":
    Main.main()
