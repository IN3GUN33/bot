#!/usr/bin/env python3
"""
Тестовый скрипт для проверки логики добавления товара
"""

import sys
import os
sys.path.append('src')

# Проверяем импорты
try:
    import item as itm
    import category
    import text_templates as tt
    from settings import Settings
    print("✅ Все модули успешно импортированы")
except ImportError as e:
    print(f"❌ Ошибка импорта: {e}")
    sys.exit(1)

def test_item_creation():
    """Тестируем создание товара"""
    print("\n🧪 Тестирование создания товара...")
    
    # Проверяем наличие категорий
    categories = category.get_cat_list()
    if not categories:
        print("❌ Нет категорий для тестирования")
        return False
    
    cat = categories[0]
    print(f"📁 Используем категорию: {cat.get_name()} (ID: {cat.get_id()})")
    
    # Тестовые данные
    test_data = {
        "name": "Тестовый товар",
        "price": 99.99,
        "cat_id": cat.get_id(),
        "desc": "Описание тестового товара",
        "image_id": "None"
    }
    
    try:
        # Создаем товар
        new_item = itm.create_item(
            name=test_data["name"],
            price=test_data["price"],
            cat_id=test_data["cat_id"],
            desc=test_data["desc"],
            image_id=test_data["image_id"]
        )
        
        print(f"✅ Товар создан: {new_item.get_name()} (ID: {new_item.get_id()})")
        
        # Проверяем данные
        assert new_item.get_name() == test_data["name"]
        assert new_item.get_price() == test_data["price"]
        assert new_item.get_cat_id() == test_data["cat_id"]
        assert new_item.get_desc() == test_data["desc"]
        assert new_item.get_image_id() == test_data["image_id"]
        
        print("✅ Все данные товара корректны")
        
        # Удаляем тестовый товар
        new_item.delete()
        print("🗑️ Тестовый товар удален")
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка при создании товара: {e}")
        return False

def test_text_templates():
    """Тестируем текстовые шаблоны"""
    print("\n📝 Тестирование текстовых шаблонов...")
    
    try:
        # Проверяем основные шаблоны
        assert hasattr(tt, 'error')
        assert hasattr(tt, 'or_press_back')
        assert hasattr(tt, 'get_item_card')
        
        print("✅ Все необходимые текстовые шаблоны найдены")
        return True
        
    except Exception as e:
        print(f"❌ Ошибка в текстовых шаблонах: {e}")
        return False

def test_settings():
    """Тестируем настройки"""
    print("\n⚙️ Тестирование настроек...")
    
    try:
        settings = Settings()
        
        # Проверяем основные методы
        debug_mode = settings.is_debug()
        image_enabled = settings.is_item_image_enabled()
        
        print(f"🔧 Режим отладки: {debug_mode}")
        print(f"🖼️ Изображения товаров: {image_enabled}")
        print("✅ Настройки работают корректно")
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка в настройках: {e}")
        return False

def main():
    """Основная функция тестирования"""
    print("🚀 Запуск тестирования логики добавления товара")
    print("=" * 60)
    
    # Проверяем наличие базы данных
    if not os.path.exists("data.db"):
        print("❌ Файл data.db не найден!")
        print("💡 Запустите installer.py для создания базы данных")
        return False
    
    tests = [
        test_settings,
        test_text_templates,
        test_item_creation
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        else:
            print("❌ Тест провален!")
    
    print("\n" + "=" * 60)
    print(f"📊 Результаты: {passed}/{total} тестов пройдено")
    
    if passed == total:
        print("🎉 Все тесты пройдены! Логика добавления товара работает корректно.")
        return True
    else:
        print("⚠️ Некоторые тесты провалены. Проверьте ошибки выше.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)