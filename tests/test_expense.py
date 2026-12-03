"""
Тесты для класса Expense.
"""

import unittest
from finance_tracker.expense import Expense


class TestExpense(unittest.TestCase):
    """
    Тестовый класс для проверки работы класса Expense.
    """

    def test_create_valid_expense(self):
        """
        Проверяет создание расхода с валидными данными.
        """
        expense = Expense('2026-11-15', 500, 'Еда', 'еда')
        self.assertEqual(expense.category, 'еда')
        self.assertEqual(expense.amount, 500.0)

    def test_invalid_category(self):
        """
        Проверяет, что недопустимая категория вызывает ValueError.
        """
        with self.assertRaises(ValueError):
            Expense('2026-11-15', 500, 'Еда', 'неизвестная_категория')

    def test_expense_type(self):
        """
        Проверяет, что тип транзакции — 'Расход'.
        """
        expense = Expense('2026-11-15', 500, 'Еда', 'еда')
        self.assertEqual(expense.get_transaction_type(), 'Расход')

    def test_amount_with_sign(self):
        """
        Проверяет, что сумма расхода отрицательная.
        """
        expense = Expense('2026-11-15', 500, 'Еда', 'еда')
        self.assertEqual(expense.get_amount_with_sign(), -500.0)

    def test_to_dict_contains_category(self):
        """
        Проверяет, что словарь расхода содержит категорию.
        """
        expense = Expense('2026-11-15', 500, 'Еда', 'еда')
        data = expense.to_dict()
        self.assertIn('category', data)
        self.assertEqual(data['category'], 'еда')


if __name__ == '__main__':
    unittest.main()