"""
Тесты для класса Income.
"""

import unittest
from finance_tracker.income import Income


class TestIncome(unittest.TestCase):
    """
    Тестовый класс для проверки работы класса Income.
    """

    def test_create_valid_income(self):
        """
        Проверяет создание дохода с валидными данными.
        """
        income = Income('2026-11-15', 50000, 'Зарплата', 'зарплата')
        self.assertEqual(income.source, 'зарплата')
        self.assertEqual(income.amount, 50000.0)

    def test_invalid_source(self):
        """
        Проверяет, что недопустимый источник вызывает ValueError.
        """
        with self.assertRaises(ValueError):
            Income('2026-11-15', 50000, 'Зарплата', 'неизвестный_источник')

    def test_income_type(self):
        """
        Проверяет, что тип транзакции — 'Доход'.
        """
        income = Income('2026-11-15', 50000, 'Зарплата', 'зарплата')
        self.assertEqual(income.get_transaction_type(), 'Доход')

    def test_amount_with_sign(self):
        """
        Проверяет, что сумма дохода положительная.
        """
        income = Income('2026-11-15', 50000, 'Зарплата', 'зарплата')
        self.assertEqual(income.get_amount_with_sign(), 50000.0)

    def test_to_dict_contains_source(self):
        """
        Проверяет, что словарь дохода содержит источник.
        """
        income = Income('2026-11-15', 50000, 'Зарплата', 'зарплата')
        data = income.to_dict()
        self.assertIn('source', data)
        self.assertEqual(data['source'], 'зарплата')


if __name__ == '__main__':
    unittest.main()