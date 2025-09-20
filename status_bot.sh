#!/bin/bash

# Скрипт для проверки статуса Telegram бота

BOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PID_FILE="$BOT_DIR/bot.pid"
LOG_FILE="$BOT_DIR/bot.log"

cd "$BOT_DIR"

echo "=== Статус Telegram бота ==="

if [ -f "$PID_FILE" ]; then
    BOT_PID=$(cat "$PID_FILE")
    echo "PID файл найден: $BOT_PID"
    
    if kill -0 $BOT_PID 2>/dev/null; then
        echo "✅ Бот ЗАПУЩЕН (PID: $BOT_PID)"
        
        # Показываем информацию о процессе
        echo ""
        echo "📊 Информация о процессе:"
        ps -p $BOT_PID -o pid,ppid,cmd,etime,pcpu,pmem
        
        # Показываем последние строки лога
        if [ -f "$LOG_FILE" ]; then
            echo ""
            echo "📄 Последние 10 строк лога:"
            tail -n 10 "$LOG_FILE"
        fi
    else
        echo "❌ Процесс с PID $BOT_PID НЕ НАЙДЕН"
        echo "Удаляем устаревший PID файл..."
        rm -f "$PID_FILE"
    fi
else
    echo "📄 PID файл не найден"
    
    # Ищем процессы Python с main.py
    PIDS=$(pgrep -f "python.*src/main.py")
    if [ -n "$PIDS" ]; then
        echo "⚠️  Найдены процессы бота без PID файла: $PIDS"
        echo "Возможно, бот запущен вручную"
    else
        echo "❌ Бот НЕ ЗАПУЩЕН"
    fi
fi

echo ""
echo "🔧 Управление ботом:"
echo "  Запуск:     ./start_bot_daemon.sh"
echo "  Остановка:  ./stop_bot.sh"
echo "  Статус:     ./status_bot.sh"
if [ -f "$LOG_FILE" ]; then
    echo "  Логи:       tail -f $LOG_FILE"
fi