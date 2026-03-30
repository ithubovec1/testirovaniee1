class InsufficientFundsError(Exception):
    """Ошибка при попытке снять больше, чем есть на счете."""
    pass

class BankAccount:
    def __init__(self, owner: str, initial_balance: float = 0.0):
        if initial_balance < 0:
            raise ValueError("Начальный баланс не может быть отрицательным")
        self.owner = owner
        self._balance = initial_balance
        self._is_active = True

    def deposit(self, amount: float):
        if not self._is_active:
            raise Exception("Счет закрыт")
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        self._balance += amount

    def withdraw(self, amount: float):
        if not self._is_active:
            raise Exception("Счет закрыт")
        if amount <= 0:
            raise ValueError("Сумма снятия должна быть положительной")
        if amount > self._balance:
            raise InsufficientFundsError(f"Недостаточно средств. Баланс: {self._balance}")
        self._balance -= amount

    def get_balance(self) -> float:
        return self._balance

    def close(self):
        if self._balance != 0:
            raise Exception("Нельзя закрыть счет с ненулевым балансом")
        self._is_active = False