#!/bin/bash

# Скрипт для запуска Telegram бота как демона с логированием

BOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_FILE="$BOT_DIR/bot.log"
PID_FILE="$BOT_DIR/bot.pid"

cd "$BOT_DIR"

echo "=== Запуск Telegram бота ===" | tee -a "$LOG_FILE"
echo "Время: $(date)" | tee -a "$LOG_FILE"

# Проверяем, что виртуальное окружение существует
if [ ! -d ".venv" ]; then
    echo "ОШИБКА: Виртуальное окружение .venv не найдено!" | tee -a "$LOG_FILE"
    exit 1
fi

# Проверяем, что config.ini существует
if [ ! -f "config.ini" ]; then
    echo "ОШИБКА: Файл config.ini не найден!" | tee -a "$LOG_FILE"
    exit 1
fi

# Создаем необходимые директории
mkdir -p images backups

# Проверяем, не запущен ли уже бот
if [ -f "$PID_FILE" ]; then
    OLD_PID=$(cat "$PID_FILE")
    if kill -0 "$OLD_PID" 2>/dev/null; then
        echo "Бот уже запущен с PID: $OLD_PID" | tee -a "$LOG_FILE"
        exit 1
    else
        echo "Удаляем старый PID файл" | tee -a "$LOG_FILE"
        rm -f "$PID_FILE"
    fi
fi

# Устанавливаем правильные права доступа
chown -R in3gun:in3gun images/ backups/ 2>/dev/null || true
chmod 755 images/ backups/ 2>/dev/null || true

# Запускаем бота в фоновом режиме с перенаправлением вывода
echo "Запуск бота от пользователя in3gun..." | tee -a "$LOG_FILE"

if [ "$(whoami)" = "root" ]; then
    # Если мы root, переключаемся на пользователя in3gun
    echo "Переключение на пользователя in3gun..." | tee -a "$LOG_FILE"
    su - in3gun -c "cd '$BOT_DIR' && nohup .venv/bin/python src/main.py >> '$LOG_FILE' 2>&1 &"
    sleep 2
    # Получаем PID процесса бота
    BOT_PID=$(pgrep -f "python.*src/main.py" | head -1)
else
    # Если мы уже in3gun, запускаем напрямую
    nohup .venv/bin/python src/main.py >> "$LOG_FILE" 2>&1 &
    BOT_PID=$!
fi

# Сохраняем PID
if [ -n "$BOT_PID" ]; then
    echo $BOT_PID > "$PID_FILE"
    chown in3gun:in3gun "$PID_FILE" 2>/dev/null || true
    
    # Ждем немного и проверяем, что процесс запустился
    sleep 3
    if kill -0 $BOT_PID 2>/dev/null; then
        echo "✅ Бот успешно запущен от пользователя in3gun с PID: $BOT_PID" | tee -a "$LOG_FILE"
        echo "📄 Логи: $LOG_FILE"
        echo "🛑 Для остановки: ./stop_bot.sh"
        
        # Проверяем, от какого пользователя запущен процесс
        PROCESS_USER=$(ps -o user= -p $BOT_PID 2>/dev/null)
        echo "👤 Процесс запущен от пользователя: $PROCESS_USER" | tee -a "$LOG_FILE"
    else
        echo "❌ Ошибка запуска бота" | tee -a "$LOG_FILE"
        rm -f "$PID_FILE"
        exit 1
    fi
else
    echo "❌ Не удалось получить PID процесса бота" | tee -a "$LOG_FILE"
    exit 1
fi