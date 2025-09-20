#!/usr/bin/env python3
"""
Главный файл для запуска Telegram бота на Replit
"""

import os
import sys
import asyncio
from pathlib import Path

# Добавляем src в путь для импорта модулей
sys.path.insert(0, str(Path(__file__).parent / "src"))

# Импортируем модуль поддержания работы
from keep_alive import keep_alive, update_bot_status

def setup_environment():
    """Настройка окружения для Replit"""
    
    # Создаем необходимые директории
    directories = ["images", "backups", "src"]
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Директория {directory} готова")
    
    # Проверяем наличие config.ini
    if not os.path.exists("config.ini"):
        print("❌ Файл config.ini не найден!")
        print("📝 Создайте файл config.ini с настройками бота")
        return False
    
    # Проверяем наличие базы данных
    if not os.path.exists("data.db"):
        print("⚠️  База данных не найдена, будет создана при первом запуске")
    
    print("🔧 Окружение настроено для Replit")
    return True

def main():
    """Основная функция запуска"""
    
    print("🚀 Запуск Telegram бота на Replit")
    print("=" * 50)
    
    # Запускаем веб-сервер для поддержания работы
    keep_alive()
    
    # Настройка окружения
    if not setup_environment():
        update_bot_status('error')
        sys.exit(1)
    
    # Проверяем конфигурацию
    try:
        from src.replit_config import setup_replit_config
        if not setup_replit_config():
            update_bot_status('error')
            sys.exit(1)
    except Exception as e:
        print(f"❌ Ошибка конфигурации: {e}")
        update_bot_status('error')
        sys.exit(1)
    
    # Импортируем и запускаем основной модуль бота
    try:
        print("📦 Импорт модулей бота...")
        
        # Импортируем основные модули
        from src.main import dp, bot, executor
        
        print("✅ Модули успешно импортированы")
        print("🤖 Запуск бота...")
        
        # Обновляем статус
        update_bot_status('running')
        
        # Запускаем бота
        executor.start_polling(dp, skip_updates=True)
        
    except ImportError as e:
        print(f"❌ Ошибка импорта: {e}")
        print("📝 Убедитесь, что все файлы находятся в директории src/")
        update_bot_status('error')
        sys.exit(1)
    except Exception as e:
        print(f"❌ Ошибка запуска: {e}")
        update_bot_status('error')
        sys.exit(1)

if __name__ == "__main__":
    main()