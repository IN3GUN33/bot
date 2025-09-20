#!/usr/bin/env python3
"""
Скрипт быстрой настройки бота для Replit
"""

import os
import sys
from pathlib import Path

def print_header():
    """Выводит заголовок"""
    print("🚀 Настройка Telegram Shop Bot для Replit")
    print("=" * 50)

def check_secrets():
    """Проверяет наличие необходимых Secrets"""
    print("\n🔐 Проверка Secrets...")
    
    required_secrets = {
        'TELEGRAM_TOKEN': 'Токен бота от @BotFather',
        'MAIN_ADMIN_ID': 'Ваш Telegram ID'
    }
    
    missing_secrets = []
    
    for secret, description in required_secrets.items():
        value = os.getenv(secret)
        if value:
            if secret == 'TELEGRAM_TOKEN':
                print(f"✅ {secret}: {value[:10]}...{value[-10:] if len(value) > 20 else value}")
            else:
                print(f"✅ {secret}: {value}")
        else:
            print(f"❌ {secret}: НЕ НАЙДЕН ({description})")
            missing_secrets.append(secret)
    
    return missing_secrets

def check_directories():
    """Проверяет и создает необходимые директории"""
    print("\n📁 Проверка директорий...")
    
    directories = ['src', 'images', 'backups']
    
    for directory in directories:
        if os.path.exists(directory):
            print(f"✅ {directory}/ - существует")
        else:
            os.makedirs(directory, exist_ok=True)
            print(f"✅ {directory}/ - создана")

def check_files():
    """Проверяет наличие необходимых файлов"""
    print("\n📄 Проверка файлов...")
    
    required_files = {
        'main.py': 'Главный файл запуска',
        'keep_alive.py': 'Веб-сервер для поддержания работы',
        'requirements.txt': 'Python зависимости',
        '.replit': 'Конфигурация Replit',
        'src/main.py': 'Основной модуль бота',
        'src/replit_config.py': 'Конфигурация для Replit'
    }
    
    missing_files = []
    
    for file_path, description in required_files.items():
        if os.path.exists(file_path):
            print(f"✅ {file_path} - {description}")
        else:
            print(f"❌ {file_path} - НЕ НАЙДЕН ({description})")
            missing_files.append(file_path)
    
    return missing_files

def create_config_if_needed():
    """Создает config.ini если его нет"""
    print("\n⚙️  Проверка конфигурации...")
    
    if os.path.exists('config.ini'):
        print("✅ config.ini уже существует")
        return True
    
    token = os.getenv('TELEGRAM_TOKEN')
    admin_id = os.getenv('MAIN_ADMIN_ID')
    
    if not token or not admin_id:
        print("❌ Невозможно создать config.ini - отсутствуют обязательные Secrets")
        return False
    
    # Создаем config.ini
    config_content = f\"\"\"[main_settings]
token = {token}
mainadminid = {admin_id}
debug = {os.getenv('DEBUG', '0')}

[shop_settings]
name = {os.getenv('SHOP_NAME', 'Название магазина')}
greeting = {os.getenv('SHOP_GREETING', 'Добро пожаловать!')}
refundpolicy = {os.getenv('SHOP_REFUND_POLICY', 'Текст для вкладки "Политика возврата"')}
contacts = {os.getenv('SHOP_CONTACTS', 'Текст для вкладки "Контакты"')}
enableimage = {os.getenv('ENABLE_IMAGES', '1')}
enablesticker = {os.getenv('ENABLE_STICKER', '1')}
enabledelivery = {os.getenv('ENABLE_DELIVERY', '1')}
delivery_price = {os.getenv('DELIVERY_PRICE', '0.0')}
enablecaptcha = {os.getenv('ENABLE_CAPTCHA', '0')}

[stats_settings]
barcolor = {os.getenv('CHART_COLOR', '3299ff')}
borderwidth = {os.getenv('BORDER_WIDTH', '1')}
titlefontsize = {os.getenv('TITLE_FONT_SIZE', '20')}
axisfontsize = {os.getenv('AXIS_FONT_SIZE', '12')}
tickfontsize = {os.getenv('TICK_FONT_SIZE', '8')}
\"\"\"
    
    with open('config.ini', 'w', encoding='utf-8') as f:
        f.write(config_content)
    
    print("✅ config.ini создан из Secrets")
    return True

def print_instructions(missing_secrets, missing_files):
    """Выводит инструкции по исправлению проблем"""
    
    if missing_secrets:
        print("\n❌ ТРЕБУЕТСЯ НАСТРОЙКА SECRETS")
        print("=" * 40)
        print("1. Откройте вкладку 'Secrets' (замок в левой панели)")
        print("2. Добавьте следующие переменные:")
        
        for secret in missing_secrets:
            if secret == 'TELEGRAM_TOKEN':
                print(f"   {secret} = токен_от_BotFather")
            elif secret == 'MAIN_ADMIN_ID':
                print(f"   {secret} = ваш_telegram_id")
        
        print("3. Перезапустите бота")
        print("\n📝 Как получить:")
        print("• Токен: напишите @BotFather в Telegram, создайте бота")
        print("• Telegram ID: напишите @userinfobot в Telegram")
    
    if missing_files:
        print("\n❌ ОТСУТСТВУЮТ ФАЙЛЫ")
        print("=" * 40)
        print("Убедитесь, что все файлы проекта загружены в Replit:")
        for file_path in missing_files:
            print(f"• {file_path}")

def print_success():
    """Выводит сообщение об успешной настройке"""
    print("\n🎉 НАСТРОЙКА ЗАВЕРШЕНА!")
    print("=" * 40)
    print("✅ Все необходимые компоненты готовы")
    print("🚀 Нажмите кнопку 'Run' для запуска бота")
    print("🌐 После запуска откройте URL вашего Replit для мониторинга")
    print("\n📋 Полезные ссылки:")
    print("• Главная: https://ваш-replit.repl.co/")
    print("• Пинг: https://ваш-replit.repl.co/ping")
    print("• Статус: https://ваш-replit.repl.co/status")

def main():
    """Основная функция настройки"""
    print_header()
    
    # Проверяем Secrets
    missing_secrets = check_secrets()
    
    # Проверяем директории
    check_directories()
    
    # Проверяем файлы
    missing_files = check_files()
    
    # Создаем конфигурацию
    config_created = create_config_if_needed()
    
    # Выводим результат
    if missing_secrets or missing_files or not config_created:
        print_instructions(missing_secrets, missing_files)
        return False
    else:
        print_success()
        return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)