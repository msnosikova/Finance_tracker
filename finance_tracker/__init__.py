#!/usr/bin/env python

"""
Пакет finance_tracker для учёта расходов и доходов.

Предоставляет функционал для:
- Добавления операций (расходов и доходов)
- Расчёта баланса
- Фильтрации операций по дате
- Сводки по категориям
- Вывода детального отчёта
"""

from .constants import Constants
from .transaction import Transaction
from .expense import Expense
from .income import Income

__version__ = '1.0.0'
__author__ = 'Носикова Мария'

__all__ = ['Constants', 'Transaction', 'Expense', 'Income']


if __name__ == '__main__':
    pass
