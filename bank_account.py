class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            return False
        self.__balance -= amount
        return True

if __name__ == '__main__':
    account = BankAccount(int(input()))
    for _ in range(int(input())):
        action, amount = input().split()
        if action == 'deposit':
            ok = account.deposit(int(amount))
        else:
            ok = account.withdraw(int(amount))
        print('Done' if ok else 'Rejected')
    print('Balance:', account.balance)
    private = hasattr(account, '_BankAccount__balance')
    try:
        account.balance = -1
        read_only = False
    except AttributeError:
        read_only = True
    print('Protected' if private and read_only else 'Not protected')
