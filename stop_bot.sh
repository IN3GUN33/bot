#!/bin/bash

# Скрипт для остановки Telegram бота

BOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_FILE="$BOT_DIR/bot.log"
PID_FILE="$BOT_DIR/bot.pid"

cd "$BOT_DIR"

echo "=== Остановка Telegram бота ===" | tee -a "$LOG_FILE"
echo "Время: $(date)" | tee -a "$LOG_FILE"

# Проверяем, есть ли файл с PID
if [ -f "$PID_FILE" ]; then
    BOT_PID=$(cat "$PID_FILE")
    echo "Найден PID бота: $BOT_PID" | tee -a "$LOG_FILE"
    
    # Проверяем, запущен ли процесс
    if kill -0 $BOT_PID 2>/dev/null; then
        echo "Останавливаем бота..." | tee -a "$LOG_FILE"
        kill $BOT_PID
        sleep 3
        
        # Проверяем, завершился ли процесс
        if kill -0 $BOT_PID 2>/dev/null; then
            echo "Принудительная остановка..." | tee -a "$LOG_FILE"
            kill -9 $BOT_PID
            sleep 1
        fi
        
        if ! kill -0 $BOT_PID 2>/dev/null; then
            echo "✅ Бот остановлен" | tee -a "$LOG_FILE"
        else
            echo "❌ Не удалось остановить бота" | tee -a "$LOG_FILE"
        fi
        rm -f "$PID_FILE"
    else
        echo "Процесс с PID $BOT_PID не найден" | tee -a "$LOG_FILE"
        rm -f "$PID_FILE"
    fi
else
    echo "Файл $PID_FILE не найден" | tee -a "$LOG_FILE"
    echo "Попытка найти и остановить процессы бота..." | tee -a "$LOG_FILE"
    
    # Ищем процессы Python с main.py
    PIDS=$(pgrep -f "python.*src/main.py")
    if [ -n "$PIDS" ]; then
        echo "Найдены процессы бота: $PIDS" | tee -a "$LOG_FILE"
        kill $PIDS
        sleep 2
        echo "Процессы остановлены" | tee -a "$LOG_FILE"
    else
        echo "Процессы бота не найдены" | tee -a "$LOG_FILE"
    fi
fi