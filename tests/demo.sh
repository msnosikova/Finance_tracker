#!/bin/bash

# Демонстрационный скрипт для пакета finance_tracker
# Показывает все возможности программы

echo "========================================="
echo "Демонстрация Finance Tracker v0.0.1"
echo "========================================="
echo ""

# Очищаем предыдущие данные
rm -f finance_data.json

echo "1. Добавляем расход (еда):"
finance_tracker add expense 2024-01-15 500 "Покупка продуктов" еда
echo ""

echo "2. Добавляем расход (транспорт):"
finance_tracker add expense 2024-01-16 150 "Проездной" транспорт
echo ""

echo "3. Добавляем доход (зарплата):"
finance_tracker add income 2024-01-15 50000 "Зарплата за январь" зарплата
echo ""

echo "4. Добавляем доход (фриланс):"
finance_tracker add income 2024-01-20 15000 "Проект на фрилансе" фриланс
echo ""

echo "5. Показываем баланс:"
finance_tracker balance
echo ""

echo "6. Показываем сводку по категориям:"
finance_tracker summary
echo ""

echo "7. Показываем детальный отчёт:"
finance_tracker report
echo ""

echo "8. Фильтруем операции за 15 января:"
finance_tracker filter 2024-01-15 2024-01-15
echo ""

echo "9. Вызываем справку:"
finance_tracker --help
echo ""

echo "========================================="
echo "Демонстрация завершена!"
echo "========================================="