#!/usr/bin/env python

"""
Модуль для работы с доходами.

Содержит класс Income, который наследует от Transaction и представляет доходы.
"""

from .transaction import Transaction
from .constants import Constants


class Income(Transaction):
    """
    Класс для представления дохода.

    Наследует от Transaction и добавляет источник дохода.

    Атрибуты:
        _source: Источник дохода (зарплата, фриланс, подарок и т.д.).
    """

    def __init__(self, date, amount, description, source):
        """
        Инициализирует объект Income.

        :param date: Дата дохода в формате YYYY-MM-DD.
        :param amount: Сумма дохода.
        :param description: Описание дохода.
        :param source: Источник дохода.
        :raises ValueError: Если источник невалиден.
        """
        self._source = None
        super().__init__(date, amount, description)
        self.source = source

    @property
    def source(self):
        """
        Возвращает источник дохода.

        :return: Источник дохода.
        """
        return self._source

    @source.setter
    def source(self, value):
        """
        Устанавливает источник дохода с проверкой.

        :param value: Источник дохода.
        :raises ValueError: Если источник не входит в список допустимых.
        """
        if value.lower() not in Constants.valid_income_sources.value:
            raise ValueError(
                f"Недопустимый источник: {value}. "
                f"Допустимые источники: {', '.join(Constants.valid_income_sources.value)}"
            )
        self._source = value.lower()

    def get_transaction_type(self):
        """
        Возвращает тип транзакции для дохода.

        :return: Строка 'Доход'.
        """
        return 'Доход'

    def get_amount_with_sign(self):
        """
        Возвращает сумму со знаком плюс (так как это доход).

        :return: Сумма дохода с положительным знаком.
        """
        return self._amount

    def __str__(self):
        """
        Возвращает строковое представление дохода.

        :return: Форматированная строка с информацией о доходе.
        """
        return f"{self._date} | {self.get_transaction_type()} | +{self._amount:.2f} | {self._source} | {self._description}"

    def to_dict(self):
        """
        Преобразует доход в словарь.

        :return: Словарь с атрибутами дохода.
        """
        data = super().to_dict()
        data['source'] = self._source
        return data


if __name__ == '__main__':
    pass
