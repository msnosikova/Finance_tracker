#!/usr/bin/env python
"""
Тесты для класса Transaction.
"""

import unittest
from finance_tracker.transaction import Transaction


class TestTransaction(unittest.TestCase):
    """
    Тестовый класс для проверки работы базового класса Transaction.
    """

    def test_create_valid_transaction(self):
        """
        Проверяет создание транзакции с валидными данными.
        """
        transaction = Transaction('2026-11-15', 1000, 'Тестовая транзакция')
        self.assertEqual(transaction.date, '2026-11-15')
        self.assertEqual(transaction.amount, 1000.0)
        self.assertEqual(transaction.description, 'Тестовая транзакция')

    def test_invalid_date_format(self):
        """
        Проверяет, что неверный формат даты вызывает ValueError.
        """
        with self.assertRaises(ValueError):
            Transaction('15-11-2026', 1000, 'Неверная дата')

    def test_negative_amount(self):
        """
        Проверяет, что отрицательная сумма вызывает ValueError.
        """
        with self.assertRaises(ValueError):
            Transaction('2026-11-15', -500, 'Отрицательная сумма')

    def test_transaction_type(self):
        """
        Проверяет, что тип транзакции возвращается корректно.
        """
        transaction = Transaction('2026-11-15', 1000, 'Тест')
        self.assertEqual(transaction.get_transaction_type(), 'Базовая транзакция')

    def test_to_dict(self):
        """
        Проверяет преобразование транзакции в словарь.
        """
        transaction = Transaction('2026-11-15', 1000, 'Тест')
        data = transaction.to_dict()
        self.assertIn('date', data)
        self.assertIn('amount', data)
        self.assertIn('description', data)
        self.assertIn('type', data)


if __name__ == '__main__':
    unittest.main()