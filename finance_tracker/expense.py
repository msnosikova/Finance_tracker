#!/usr/bin/env python

"""
Модуль для работы с расходами.

Содержит класс Expense, который наследует от Transaction и представляет расходы.
"""

from .transaction import Transaction
from .constants import Constants


class Expense(Transaction):
    """
    Класс для представления расхода.

    Наследует от Transaction и добавляет категорию расхода.

    Атрибуты:
        _category: Категория расхода (еда, транспорт, развлечения и т.д.).
    """

    def __init__(self, date, amount, description, category):
        """
        Инициализирует объект Expense.

        :param date: Дата расхода в формате YYYY-MM-DD.
        :param amount: Сумма расхода.
        :param description: Описание расхода.
        :param category: Категория расхода.
        :raises ValueError: Если категория невалидна.
        """
        self._category = None
        super().__init__(date, amount, description)
        self.category = category

    @property
    def category(self):
        """
        Возвращает категорию расхода.

        :return: Категория расхода.
        """
        return self._category

    @category.setter
    def category(self, value):
        """
        Устанавливает категорию расхода с проверкой.

        :param value: Категория расхода.
        :raises ValueError: Если категория не входит в список допустимых.
        """
        if value.lower() not in Constants.valid_expense_categories.value:
            raise ValueError(
                f"Недопустимая категория: {value}. "
                f"Допустимые категории: {', '.join(Constants.valid_expense_categories.value)}"
            )
        self._category = value.lower()

    def get_transaction_type(self):
        """
        Возвращает тип транзакции для расхода.

        :return: Строка 'Расход'.
        """
        return 'Расход'

    def get_amount_with_sign(self):
        """
        Возвращает сумму со знаком минус (так как это расход).

        :return: Сумма расхода с отрицательным знаком.
        """
        return -self._amount

    def __str__(self):
        """
        Возвращает строковое представление расхода.

        :return: Форматированная строка с информацией о расходе.
        """
        return f"{self._date} | {self.get_transaction_type()} | -{self._amount:.2f} | {self._category} | {self._description}"

    def to_dict(self):
        """
        Преобразует расход в словарь.

        :return: Словарь с атрибутами расхода.
        """
        data = super().to_dict()
        data['category'] = self._category
        return data


if __name__ == '__main__':
    pass
