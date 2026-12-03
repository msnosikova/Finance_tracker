"""
Тесты для класса Constants (Enum).
"""

import unittest
from finance_tracker.constants import Constants


class TestConstants(unittest.TestCase):
    """
    Тестовый класс для проверки работы класса констант Constants.
    """

    def test_default_balance(self):
        """
        Проверяет, что баланс по умолчанию равен 0.
        """
        self.assertEqual(Constants.default_balance.value, 0)

    def test_date_format(self):
        """
        Проверяет формат даты.
        """
        self.assertEqual(Constants.date_format.value, '%Y-%m-%d')

    def test_data_file_name(self):
        """
        Проверяет имя файла данных.
        """
        self.assertEqual(Constants.data_file_name.value, 'finance_data.json')

    def test_valid_expense_categories(self):
        """
        Проверяет, что допустимые категории расходов содержат 'еда'.
        """
        categories = Constants.valid_expense_categories.value
        self.assertIn('еда', categories)
        self.assertIn('транспорт', categories)

    def test_valid_income_sources(self):
        """
        Проверяет, что допустимые источники доходов содержат 'зарплата'.
        """
        sources = Constants.valid_income_sources.value
        self.assertIn('зарплата', sources)
        self.assertIn('фриланс', sources)


if __name__ == '__main__':
    unittest.main()