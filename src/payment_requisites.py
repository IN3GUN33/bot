"""
Модуль для работы с реквизитами оплаты
"""

import sqlite3

conn = sqlite3.connect("data.db")
c = conn.cursor()

class PaymentRequisite:
    """Класс для работы с реквизитами оплаты"""
    
    def __init__(self, requisite_id):
        self.id = requisite_id
    
    def __clist(self):
        c.execute("SELECT * FROM payment_requisites WHERE id=?", [self.id])
        result = list(c)
        if not result:
            raise ValueError(f"Реквизит с ID {self.id} не найден")
        return result[0]
    
    def get_id(self):
        return self.id
    
    def get_method(self):
        return self.__clist()[1]
    
    def set_method(self, value):
        c.execute("UPDATE payment_requisites SET method=? WHERE id=?", [value, self.id])
        conn.commit()
    
    def get_title(self):
        return self.__clist()[2]
    
    def set_title(self, value):
        c.execute("UPDATE payment_requisites SET title=? WHERE id=?", [value, self.id])
        conn.commit()
    
    def get_details(self):
        return self.__clist()[3]
    
    def set_details(self, value):
        c.execute("UPDATE payment_requisites SET details=? WHERE id=?", [value, self.id])
        conn.commit()
    
    def is_active(self):
        return self.__clist()[4] == 1
    
    def set_active(self, value):
        c.execute("UPDATE payment_requisites SET active=? WHERE id=?", [value, self.id])
        conn.commit()
    
    def delete(self):
        c.execute("DELETE FROM payment_requisites WHERE id=?", [self.id])
        conn.commit()
    
    def __repr__(self):
        return f"PaymentRequisite({self.id}: {self.get_title()})"

def get_requisites_list(method=None, active_only=True):
    """Получить список реквизитов"""
    query = "SELECT id FROM payment_requisites WHERE 1=1"
    params = []
    
    if method:
        query += " AND method=?"
        params.append(method)
    
    if active_only:
        query += " AND active=1"
    
    c.execute(query, params)
    return [PaymentRequisite(row[0]) for row in c.fetchall()]

def get_requisites_by_method(method):
    """Получить реквизиты по методу оплаты"""
    return get_requisites_list(method=method, active_only=True)

def create_requisite(method, title, details, active=True):
    """Создать новый реквизит"""
    c.execute(
        "INSERT INTO payment_requisites (method, title, details, active) VALUES (?, ?, ?, ?)",
        [method, title, details, 1 if active else 0]
    )
    conn.commit()
    
    # Получаем ID созданного реквизита
    c.execute("SELECT last_insert_rowid()")
    requisite_id = c.fetchone()[0]
    return PaymentRequisite(requisite_id)

def does_requisite_exist(requisite_id):
    """Проверить существование реквизита"""
    c.execute("SELECT COUNT(*) FROM payment_requisites WHERE id=?", [requisite_id])
    return c.fetchone()[0] > 0

def get_payment_methods():
    """Получить список доступных методов оплаты"""
    c.execute("SELECT DISTINCT method FROM payment_requisites WHERE active=1")
    return [row[0] for row in c.fetchall()]

def get_formatted_requisites():
    """Получить отформатированные реквизиты для отображения"""
    requisites = get_requisites_list(active_only=True)
    if not requisites:
        return "Реквизиты не настроены"
    
    formatted = []
    for req in requisites:
        method_emoji = "💳" if req.get_method() == "card" else "📱"
        formatted.append(f"{method_emoji} {req.get_title()}: {req.get_details()}")
    
    return "\n".join(formatted)

# Инициализация таблицы при импорте модуля
def init_payment_requisites_table():
    """Создать таблицу реквизитов если не существует"""
    c.execute("""
        CREATE TABLE IF NOT EXISTS "payment_requisites" (
            "id" INTEGER PRIMARY KEY,
            "method" TEXT NOT NULL,
            "title" TEXT NOT NULL,
            "details" TEXT NOT NULL,
            "active" INTEGER DEFAULT 1
        )
    """)
    
    # Проверяем, есть ли реквизиты
    c.execute("SELECT COUNT(*) FROM payment_requisites")
    if c.fetchone()[0] == 0:
        # Добавляем дефолтные реквизиты
        create_requisite("card", "Карта РФ", "1234 5678 9012 3456")
        create_requisite("sbp", "СБП", "+7 (900) 123-45-67")
    
    conn.commit()

# Инициализируем таблицу при импорте
try:
    init_payment_requisites_table()
except Exception as e:
    print(f"Ошибка инициализации таблицы реквизитов: {e}")