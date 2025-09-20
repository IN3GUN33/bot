#!/bin/bash

# Скрипт для запуска Telegram бота в фоновом режиме

echo "Запуск Telegram бота..."

# Переходим в директорию проекта
cd "$(dirname "$0")"

# Проверяем, что виртуальное окружение существует
if [ ! -d ".venv" ]; then
    echo "Ошибка: Виртуальное окружение .venv не найдено!"
    echo "Создайте виртуальное окружение: python3 -m venv .venv"
    exit 1
fi

# Проверяем, что config.ini существует
if [ ! -f "config.ini" ]; then
    echo "Ошибка: Файл config.ini не найден!"
    echo "Запустите installer.py для создания конфигурации"
    exit 1
fi

# Создаем необходимые директории
mkdir -p images backups

# Запускаем бота с виртуальным окружением
echo "Запуск бота с виртуальным окружением..."
.venv/bin/python src/main.py &

# Сохраняем PID процесса
BOT_PID=$!
echo "Бот запущен с PID: $BOT_PID"
echo $BOT_PID > bot.pid

echo "Бот успешно запущен в фоновом режиме!"
echo "Для остановки бота используйте: kill $BOT_PID"
echo "Или запустите: ./stop_bot.sh"