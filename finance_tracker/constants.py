#!/usr/bin/env python

"""
Модуль констант для пакета finance_tracker.

Содержит класс Constants на базе Enum для хранения всех констант пакета.
"""

from enum import Enum


DEFAULT_BALANCE = 0
VALID_EXPENSE_CATEGORIES = ('еда', 'транспорт', 'развлечения', 'здоровье', 'образование', 'другое')
VALID_INCOME_SOURCES = ('зарплата', 'фриланс', 'инвестиции', 'подарок', 'другое')
DATE_FORMAT = '%Y-%m-%d'
DATA_FILE_NAME = 'finance_data.json'


class Constants(Enum):
    """
    Класс констант пакета finance_tracker.

    Атрибуты:
        default_balance: Баланс по умолчанию.
        valid_expense_categories: Допустимые категории расходов.
        valid_income_sources: Допустимые источники доходов.
        date_format: Формат даты.
        data_file_name: Имя файла для хранения данных.
    """
    default_balance: int = DEFAULT_BALANCE
    valid_expense_categories: tuple = VALID_EXPENSE_CATEGORIES
    valid_income_sources: tuple = VALID_INCOME_SOURCES
    date_format: str = DATE_FORMAT
    data_file_name: str = DATA_FILE_NAME


if __name__ == '__main__':
    pass
