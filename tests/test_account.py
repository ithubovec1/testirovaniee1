import pytest
import sys
import os

# Добавляем путь к src, чтобы импортировать модуль
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.account import BankAccount, InsufficientFundsError

# ЮНИТ-ТЕСТЫ 10 штук эквивалентное разбиение, граничные значения

class TestBankAccountUnit:

    # 1. Тест инициализации (Граничное значение: 0)
    def test_init_zero_balance(self):
        account = BankAccount("Ivan", 0.0)
        assert account.get_balance() == 0.0

    # 2. Тест инициализации (Эквивалентное разбиение: положительное число)
    def test_init_positive_balance(self):
        account = BankAccount("Ivan", 100.50)
        assert account.get_balance() == 100.50

    # 3. Тест инициализации (Негативный сценарий: отрицательный баланс)
    def test_init_negative_balance_raises_error(self):
        with pytest.raises(ValueError):
            BankAccount("Ivan", -50.0)

    # 4. Тест депозита (Эквивалентное разбиение: валидное число)
    def test_deposit_valid_amount(self):
        account = BankAccount("Ivan", 100)
        account.deposit(50)
        assert account.get_balance() == 150

    # 5. Тест депозита (Граничное значение: 0)
    def test_deposit_zero_raises_error(self):
        account = BankAccount("Ivan", 100)
        with pytest.raises(ValueError):
            account.deposit(0)

    # 6. Тест депозита (Негативный сценарий: отрицательное число)
    def test_deposit_negative_raises_error(self):
        account = BankAccount("Ivan", 100)
        with pytest.raises(ValueError):
            account.deposit(-10)

    # 7. Тест снятия средств (Успешное снятие)
    def test_withdraw_success(self):
        account = BankAccount("Ivan", 100)
        account.withdraw(40)
        assert account.get_balance() == 60

    # 8. Тест снятия средств (Граничное значение: снятие всего баланса)
    def test_withdraw_exact_balance(self):
        account = BankAccount("Ivan", 100)
        account.withdraw(100)
        assert account.get_balance() == 0

    # 9. Тест снятия средств (Ошибка: недостаточно средств)
    def test_withdraw_insufficient_funds(self):
        account = BankAccount("Ivan", 50)
        with pytest.raises(InsufficientFundsError):
            account.withdraw(60)

    # 10. Тест закрытия счета (Условие: баланс должен быть 0)
    def test_close_account_with_balance_raises_error(self):
        account = BankAccount("Ivan", 10)
        with pytest.raises(Exception):
            account.close()


# ФУНКЦИОНАЛЬНЫЕ ТЕСТЫ 2 штуки проверяют сценарии использования (User Flow)


class TestBankAccountFunctional:

    # Функциональный тест 1: Полный жизненный цикл счета
    def test_full_lifecycle_scenario(self):
        # Предусловие: Создание счета
        acc = BankAccount("Alice", 1000)
        
        # Действие 1: Пополнение зарплаты
        acc.deposit(2000)
        
        # Действие 2: Оплата счетов
        acc.withdraw(500)
        acc.withdraw(300)
        
        # Проверка: Итоговый баланс
        # 1000 + 2000 - 500 - 300 = 2200
        assert acc.get_balance() == 2200
        
        # Действие 3: Обнуление и закрытие
        acc.withdraw(2200)
        acc.close()
        assert acc._is_active == False

    # Функциональный тест 2: Сценарий блокировки операций на закрытом счете
    def test_operations_on_closed_account_scenario(self):
        acc = BankAccount("Bob", 0)
        
        # Закрываем счет
        acc.close()
        
        # Попытка операции на закрытом счете должна падать
        with pytest.raises(Exception):
            acc.deposit(100)
            
        with pytest.raises(Exception):
            acc.withdraw(100)