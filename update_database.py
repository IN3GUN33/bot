#!/usr/bin/env python3
"""
Скрипт для обновления базы данных с новыми функциями
"""

import sqlite3
import os

def update_database():
    """Обновляет базу данных для поддержки новых функций"""
    
    print("🔄 Обновление базы данных...")
    
    if not os.path.exists("data.db"):
        print("❌ Файл data.db не найден!")
        return False
    
    # Создаем резервную копию
    import shutil
    backup_name = f"data_backup_{int(__import__('time').time())}.db"
    shutil.copy2("data.db", backup_name)
    print(f"💾 Создана резервная копия: {backup_name}")
    
    conn = sqlite3.connect("data.db")
    c = conn.cursor()
    
    try:
        # Добавляем новые колонки в таблицу orders
        print("📦 Обновление таблицы orders...")
        
        # Проверяем, существуют ли уже новые колонки
        c.execute("PRAGMA table_info(orders)")
        columns = [column[1] for column in c.fetchall()]
        
        if 'payment_method' not in columns:
            c.execute("ALTER TABLE orders ADD COLUMN payment_method TEXT DEFAULT 'card'")
            print("  ✅ Добавлена колонка payment_method")
        
        if 'payment_receipt_id' not in columns:
            c.execute("ALTER TABLE orders ADD COLUMN payment_receipt_id TEXT")
            print("  ✅ Добавлена колонка payment_receipt_id")
        
        if 'payment_confirmed' not in columns:
            c.execute("ALTER TABLE orders ADD COLUMN payment_confirmed INTEGER DEFAULT 0")
            print("  ✅ Добавлена колонка payment_confirmed")
        
        if 'payment_confirmed_by' not in columns:
            c.execute("ALTER TABLE orders ADD COLUMN payment_confirmed_by INTEGER")
            print("  ✅ Добавлена колонка payment_confirmed_by")
        
        if 'payment_date' not in columns:
            c.execute("ALTER TABLE orders ADD COLUMN payment_date TEXT")
            print("  ✅ Добавлена колонка payment_date")
        
        # Создаем таблицу реквизитов
        print("💳 Создание таблицы payment_requisites...")
        c.execute("""
            CREATE TABLE IF NOT EXISTS "payment_requisites" (
                "id" INTEGER PRIMARY KEY,
                "method" TEXT NOT NULL,
                "title" TEXT NOT NULL,
                "details" TEXT NOT NULL,
                "active" INTEGER DEFAULT 1
            )
        """)
        
        # Проверяем, есть ли уже реквизиты
        c.execute("SELECT COUNT(*) FROM payment_requisites")
        if c.fetchone()[0] == 0:
            # Добавляем дефолтные реквизиты
            c.execute(
                "INSERT INTO payment_requisites (method, title, details, active) VALUES (?, ?, ?, ?)",
                ["card", "Карта РФ", "1234 5678 9012 3456", 1]
            )
            c.execute(
                "INSERT INTO payment_requisites (method, title, details, active) VALUES (?, ?, ?, ?)",
                ["sbp", "СБП", "+7 (900) 123-45-67", 1]
            )
            print("  ✅ Добавлены дефолтные реквизиты")
        
        # Создаем таблицу городов
        print("🏙️ Создание таблицы cities...")
        c.execute("""
            CREATE TABLE IF NOT EXISTS "cities" (
                "id" INTEGER PRIMARY KEY,
                "name" TEXT NOT NULL
            )
        """)
        
        # Проверяем, есть ли уже города
        c.execute("SELECT COUNT(*) FROM cities")
        if c.fetchone()[0] == 0:
            c.execute("INSERT INTO cities (name) VALUES (?)", ["Москва"])
            print("  ✅ Добавлен дефолтный город")
        
        # Создаем таблицу доступности товаров (как в runtime-логике: наличие строки = доступно)
        print("📍 Создание таблицы item_availability...")
        c.execute("""
            CREATE TABLE IF NOT EXISTS item_availability (
                item_id INTEGER NOT NULL,
                city_id INTEGER NOT NULL,
                order_type INTEGER NOT NULL,
                PRIMARY KEY (item_id, city_id, order_type)
            )
        """)
        
        # Создаем таблицу тикетов поддержки
        print("🎫 Создание таблицы support_tickets...")
        c.execute("""
            CREATE TABLE IF NOT EXISTS "support_tickets" (
                "id" INTEGER PRIMARY KEY,
                "user_id" INTEGER NOT NULL,
                "subject" TEXT NOT NULL,
                "message" TEXT NOT NULL,
                "status" INTEGER DEFAULT 0,
                "created_date" TEXT NOT NULL,
                "closed_date" TEXT,
                "operator_id" INTEGER
            )
        """)
        
        # Добавляем новые колонки в таблицу users (чтобы не делать этого на лету из кода)
        print("👥 Обновление таблицы users...")
        c.execute("PRAGMA table_info(users)")
        user_columns = [column[1] for column in c.fetchall()]
        
        if 'city_id' not in user_columns:
            c.execute("ALTER TABLE users ADD COLUMN city_id INTEGER DEFAULT 1")
            print("  ✅ Добавлена колонка city_id")
        
        if 'order_type' not in user_columns:
            c.execute("ALTER TABLE users ADD COLUMN order_type INTEGER DEFAULT 0")
            print("  ✅ Добавлена колонка order_type")
        
        conn.commit()
        print("✅ База данных успешно обновлена!")
        return True
        
    except Exception as e:
        print(f"❌ Ошибка при обновлении базы данных: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()

def main():
    """Основная функция"""
    print("🚀 Скрипт обновления базы данных для новых функций")
    print("=" * 60)
    
    if update_database():
        print("\n🎉 Обновление завершено успешно!")
        print("📝 Новые функции:")
        print("  • Система оплаты с чеками")
        print("  • Управление реквизитами")
        print("  • Поддержка пользователей")
        print("  • Доступность товаров по городам")
        print("  • Типы заказов (готовый/доставка)")
    else:
        print("\n❌ Обновление не удалось!")
        print("💾 Восстановите базу данных из резервной копии при необходимости")

if __name__ == "__main__":
    main()