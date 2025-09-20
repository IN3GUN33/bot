-- Обновление базы данных для системы оплаты с чеками

-- Добавляем новые поля в таблицу заказов
ALTER TABLE orders ADD COLUMN payment_method TEXT DEFAULT 'card'; -- 'card' или 'sbp'
ALTER TABLE orders ADD COLUMN payment_receipt_id TEXT; -- ID файла чека
ALTER TABLE orders ADD COLUMN payment_confirmed INTEGER DEFAULT 0; -- 0 - не подтверждена, 1 - подтверждена
ALTER TABLE orders ADD COLUMN payment_confirmed_by INTEGER; -- ID оператора, подтвердившего оплату
ALTER TABLE orders ADD COLUMN payment_date TEXT; -- Дата подтверждения оплаты

-- Создаем таблицу для хранения реквизитов оплаты
CREATE TABLE IF NOT EXISTS "payment_requisites" (
    "id" INTEGER PRIMARY KEY,
    "method" TEXT NOT NULL, -- 'card' или 'sbp'
    "title" TEXT NOT NULL, -- Название (например, "Карта Сбербанка")
    "details" TEXT NOT NULL, -- Реквизиты (номер карты, номер телефона и т.д.)
    "active" INTEGER DEFAULT 1 -- Активны ли реквизиты
);

-- Создаем таблицу для городов (если не существует)
CREATE TABLE IF NOT EXISTS "cities" (
    "id" INTEGER PRIMARY KEY,
    "name" TEXT NOT NULL
);

-- Создаем таблицу для доступности товаров по городам и типам заказов
-- Наличие строки = товар доступен; составной первичный ключ исключает дублирование
CREATE TABLE IF NOT EXISTS "item_availability" (
    "item_id" INTEGER NOT NULL,
    "city_id" INTEGER NOT NULL,
    "order_type" INTEGER NOT NULL, -- 0 - готовый, 1 - доставка
    PRIMARY KEY (item_id, city_id, order_type),
    FOREIGN KEY (item_id) REFERENCES items (id),
    FOREIGN KEY (city_id) REFERENCES cities (id)
);

-- Создаем таблицу для тикетов поддержки
CREATE TABLE IF NOT EXISTS "support_tickets" (
    "id" INTEGER PRIMARY KEY,
    "user_id" INTEGER NOT NULL,
    "subject" TEXT NOT NULL,
    "message" TEXT NOT NULL,
    "status" INTEGER DEFAULT 0, -- 0 - открыт, 1 - закрыт
    "created_date" TEXT NOT NULL,
    "closed_date" TEXT,
    "operator_id" INTEGER -- ID оператора, обработавшего тикет
);

-- Добавляем поля для пользователей
ALTER TABLE users ADD COLUMN city_id INTEGER DEFAULT 1; -- Выбранный город
ALTER TABLE users ADD COLUMN order_type INTEGER DEFAULT 0; -- Выбранный тип заказа

-- Вставляем дефолтные реквизиты
INSERT OR IGNORE INTO payment_requisites (method, title, details, active) VALUES 
('card', 'Карта РФ', '1234 5678 9012 3456', 1),
('sbp', 'СБП', '+7 (900) 123-45-67', 1);

-- Вставляем дефолтный город
INSERT OR IGNORE INTO cities (name) VALUES ('Москва');