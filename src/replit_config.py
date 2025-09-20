"""
Модуль для работы с конфигурацией на Replit
Поддерживает как переменные окружения, так и config.ini
"""

import os
import configparser
from pathlib import Path

class ReplitConfig:
    """Класс для управления конфигурацией на Replit"""
    
    def __init__(self):
        self.config_file = "config.ini"
        self.config = configparser.ConfigParser()
        self._load_config()
    
    def _load_config(self):
        """Загружает конфигурацию из файла или создает с переменными окружения"""
        
        if os.path.exists(self.config_file):
            # Загружаем существующий config.ini
            self.config.read(self.config_file)
            print(f"✅ Загружен config.ini")
        else:
            # Создаем config.ini из переменных окружения
            print("⚠️  config.ini не найден, создаем из переменных окружения...")
            self._create_from_env()
    
    def _create_from_env(self):
        """Создает config.ini из переменных окружения Replit"""
        
        # Основные настройки
        self.config['main_settings'] = {
            'token': os.getenv('TELEGRAM_TOKEN', ''),
            'mainadminid': os.getenv('MAIN_ADMIN_ID', ''),
            'debug': os.getenv('DEBUG', '0')
        }
        
        # Настройки магазина
        self.config['shop_settings'] = {
            'name': os.getenv('SHOP_NAME', 'Название магазина'),
            'greeting': os.getenv('SHOP_GREETING', 'Добро пожаловать!'),
            'refundpolicy': os.getenv('SHOP_REFUND_POLICY', 'Текст для вкладки "Политика возврата"'),
            'contacts': os.getenv('SHOP_CONTACTS', 'Текст для вкладки "Контакты"'),
            'enableimage': os.getenv('ENABLE_IMAGES', '1'),
            'enablesticker': os.getenv('ENABLE_STICKER', '1'),
            'enabledelivery': os.getenv('ENABLE_DELIVERY', '1'),
            'delivery_price': os.getenv('DELIVERY_PRICE', '0.0'),
            'enablecaptcha': os.getenv('ENABLE_CAPTCHA', '0')
        }
        
        # Настройки графиков
        self.config['stats_settings'] = {
            'barcolor': os.getenv('CHART_COLOR', '3299ff'),
            'borderwidth': os.getenv('BORDER_WIDTH', '1'),
            'titlefontsize': os.getenv('TITLE_FONT_SIZE', '20'),
            'axisfontsize': os.getenv('AXIS_FONT_SIZE', '12'),
            'tickfontsize': os.getenv('TICK_FONT_SIZE', '8')
        }
        
        # Сохраняем config.ini
        self._save_config()
        print("✅ config.ini создан из переменных окружения")
    
    def _save_config(self):
        """Сохраняет конфигурацию в файл"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            self.config.write(f)
    
    def get_token(self):
        """Получает токен бота"""
        token = self.config.get('main_settings', 'token', fallback='')
        if not token:
            token = os.getenv('TELEGRAM_TOKEN', '')
        return token
    
    def get_admin_id(self):
        """Получает ID главного администратора"""
        admin_id = self.config.get('main_settings', 'mainadminid', fallback='')
        if not admin_id:
            admin_id = os.getenv('MAIN_ADMIN_ID', '')
        return admin_id
    
    def validate_config(self):
        """Проверяет корректность конфигурации"""
        errors = []
        
        token = self.get_token()
        if not token:
            errors.append("❌ Не указан TELEGRAM_TOKEN")
        elif not token.count(':') == 1:
            errors.append("❌ Неверный формат TELEGRAM_TOKEN")
        
        admin_id = self.get_admin_id()
        if not admin_id:
            errors.append("❌ Не указан MAIN_ADMIN_ID")
        elif not admin_id.isdigit():
            errors.append("❌ MAIN_ADMIN_ID должен быть числом")
        
        return errors
    
    def print_config_status(self):
        """Выводит статус конфигурации"""
        print("\n📋 Статус конфигурации:")
        print("=" * 30)
        
        token = self.get_token()
        if token:
            print(f"🤖 Токен бота: {token[:10]}...{token[-10:] if len(token) > 20 else token}")
        else:
            print("❌ Токен бота: НЕ УКАЗАН")
        
        admin_id = self.get_admin_id()
        if admin_id:
            print(f"👤 ID администратора: {admin_id}")
        else:
            print("❌ ID администратора: НЕ УКАЗАН")
        
        print(f"🏪 Название магазина: {self.config.get('shop_settings', 'name', fallback='НЕ УКАЗАНО')}")
        print(f"🖼️  Изображения: {'✅ Включены' if self.config.get('shop_settings', 'enableimage', fallback='0') == '1' else '❌ Отключены'}")
        print(f"🚚 Доставка: {'✅ Включена' if self.config.get('shop_settings', 'enabledelivery', fallback='0') == '1' else '❌ Отключена'}")
        print(f"🔍 Отладка: {'✅ Включена' if self.config.get('main_settings', 'debug', fallback='0') == '1' else '❌ Отключена'}")
        
        errors = self.validate_config()
        if errors:
            print("\n⚠️  Ошибки конфигурации:")
            for error in errors:
                print(f"  {error}")
        else:
            print("\n✅ Конфигурация корректна")

def setup_replit_config():
    """Настройка конфигурации для Replit"""
    config = ReplitConfig()
    config.print_config_status()
    
    errors = config.validate_config()
    if errors:
        print("\n❌ Обнаружены ошибки в конфигурации!")
        print("📝 Для исправления:")
        print("1. Откройте вкладку 'Secrets' в Replit")
        print("2. Добавьте переменные:")
        print("   - TELEGRAM_TOKEN: токен вашего бота")
        print("   - MAIN_ADMIN_ID: ваш Telegram ID")
        print("3. Перезапустите бота")
        return False
    
    return True

if __name__ == "__main__":
    setup_replit_config()