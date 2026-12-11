class BankAccount:
    def __init__(self, balance=0):
        if balance < 0:
            raise ValueError("Starting balance cannot be negative.")
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")
        if amount > self._balance:
            return False
        self._balance -= amount
        return True


def read_amount(prompt, allow_zero=False):
    while True:
        try:
            amount = float(input(prompt))
        except ValueError:
            print("Enter a valid positive amount.")
            continue
        if amount < 0 or (amount == 0 and not allow_zero):
            print("Enter a valid positive amount.")
            continue
        return amount


account = BankAccount(read_amount("Starting balance: ", allow_zero=True))
account.deposit(read_amount("Deposit amount: "))
while True:
    amount = read_amount("Withdrawal amount: ")
    if account.withdraw(amount):
        break
    print("Withdrawal refused: insufficient balance.")
print(f"Balance: {account.balance:g}")
