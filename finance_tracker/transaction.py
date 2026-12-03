#!/usr/bin/env python

"""
Модуль для работы с базовой транзакцией.

Содержит класс Transaction, который является базовым для всех финансовых операций.
"""

from datetime import datetime
from .constants import Constants


class Transaction:
    """
    Базовый класс для представления финансовой транзакции.

    Атрибуты:
        _date: Дата транзакции в формате YYYY-MM-DD.
        _amount: Сумма транзакции (положительное число).
        _description: Описание транзакции.
        _created_at: Время создания записи.
    """

    def __init__(self, date, amount, description):
        """
        Инициализирует объект Transaction.

        :param date: Дата транзакции в формате YYYY-MM-DD.
        :param amount: Сумма транзакции (должна быть положительной).
        :param description: Описание транзакции.
        :raises ValueError: Если дата в неверном формате или сумма отрицательная.
        """
        self._date = None
        self._amount = None
        self._description = None
        self._created_at = datetime.now()

        self.date = date
        self.amount = amount
        self.description = description

    @property
    def date(self):
        """
        Возвращает дату транзакции.

        :return: Дата в формате YYYY-MM-DD.
        """
        return self._date

    @date.setter
    def date(self, value):
        """
        Устанавливает дату транзакции с проверкой формата.

        :param value: Дата в формате YYYY-MM-DD.
        :raises ValueError: Если формат даты неверный.
        """
        try:
            datetime.strptime(value, Constants.date_format.value)
            self._date = value
        except ValueError:
            raise ValueError(f"Неверный формат даты: {value}. Используйте YYYY-MM-DD.")

    @property
    def amount(self):
        """
        Возвращает сумму транзакции.

        :return: Сумма транзакции.
        """
        return self._amount

    @amount.setter
    def amount(self, value):
        """
        Устанавливает сумму транзакции с проверкой.

        :param value: Сумма транзакции.
        :raises ValueError: Если сумма отрицательная или не является числом.
        """
        try:
            amount = float(value)
            if amount < 0:
                raise ValueError(f"Сумма не может быть отрицательной: {amount}")
            self._amount = amount
        except (ValueError, TypeError) as error:
            raise ValueError(f"Неверная сумма: {value}. Должно быть положительное число.") from error

    @property
    def description(self):
        """
        Возвращает описание транзакции.

        :return: Описание транзакции.
        """
        return self._description

    @description.setter
    def description(self, value):
        """
        Устанавливает описание транзакции.

        :param value: Описание транзакции.
        """
        self._description = str(value)

    def get_transaction_type(self):
        """
        Возвращает тип транзакции.

        :return: Строка с типом транзакции.
        """
        return 'Базовая транзакция'

    def get_amount_with_sign(self):
        """
        Возвращает сумму транзакции (для базового класса — положительная).

        :return: Сумма транзакции.
        """
        return self._amount

    def __str__(self):
        """
        Возвращает строковое представление транзакции.

        :return: Форматированная строка с информацией о транзакции.
        """
        return f"{self._date} | {self.get_transaction_type()} | {self._amount:.2f} | {self._description}"

    def to_dict(self):
        """
        Преобразует транзакцию в словарь.

        :return: Словарь с атрибутами транзакции.
        """
        return {
            'date': self._date,
            'amount': self._amount,
            'description': self._description,
            'type': self.get_transaction_type(),
            'created_at': self._created_at.isoformat()
        }


if __name__ == '__main__':
    pass
