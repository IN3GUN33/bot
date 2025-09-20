"""
Модуль для работы с тикетами поддержки
"""

import sqlite3
from datetime import datetime

conn = sqlite3.connect("data.db")
c = conn.cursor()

class SupportTicket:
    """Класс для работы с тикетами поддержки"""
    
    def __init__(self, ticket_id):
        self.id = ticket_id
    
    def __clist(self):
        c.execute("SELECT * FROM support_tickets WHERE id=?", [self.id])
        result = list(c)
        if not result:
            raise ValueError(f"Тикет с ID {self.id} не найден")
        return result[0]
    
    def get_id(self):
        return self.id
    
    def get_user_id(self):
        return self.__clist()[1]
    
    def get_subject(self):
        return self.__clist()[2]
    
    def set_subject(self, value):
        c.execute("UPDATE support_tickets SET subject=? WHERE id=?", [value, self.id])
        conn.commit()
    
    def get_message(self):
        return self.__clist()[3]
    
    def set_message(self, value):
        c.execute("UPDATE support_tickets SET message=? WHERE id=?", [value, self.id])
        conn.commit()
    
    def get_status(self):
        return self.__clist()[4]
    
    def set_status(self, value):
        c.execute("UPDATE support_tickets SET status=? WHERE id=?", [value, self.id])
        conn.commit()
    
    def get_status_string(self):
        return "Закрыт" if self.get_status() == 1 else "Открыт"
    
    def is_open(self):
        return self.get_status() == 0
    
    def is_closed(self):
        return self.get_status() == 1
    
    def get_created_date(self):
        return self.__clist()[5]
    
    def get_closed_date(self):
        return self.__clist()[6]
    
    def set_closed_date(self, value=None):
        if value is None:
            value = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        c.execute("UPDATE support_tickets SET closed_date=? WHERE id=?", [value, self.id])
        conn.commit()
    
    def get_operator_id(self):
        return self.__clist()[7]
    
    def set_operator_id(self, value):
        c.execute("UPDATE support_tickets SET operator_id=? WHERE id=?", [value, self.id])
        conn.commit()
    
    def close_ticket(self, operator_id):
        """Закрыть тикет"""
        self.set_status(1)
        self.set_operator_id(operator_id)
        self.set_closed_date()
    
    def reopen_ticket(self):
        """Переоткрыть тикет"""
        self.set_status(0)
        c.execute("UPDATE support_tickets SET closed_date=NULL, operator_id=NULL WHERE id=?", [self.id])
        conn.commit()
    
    def delete(self):
        c.execute("DELETE FROM support_tickets WHERE id=?", [self.id])
        conn.commit()
    
    def __repr__(self):
        return f"SupportTicket({self.id}: {self.get_subject()})"

def get_tickets_list(user_id=None, status=None, operator_id=None):
    """Получить список тикетов"""
    query = "SELECT id FROM support_tickets WHERE 1=1"
    params = []
    
    if user_id is not None:
        query += " AND user_id=?"
        params.append(user_id)
    
    if status is not None:
        query += " AND status=?"
        params.append(status)
    
    if operator_id is not None:
        query += " AND operator_id=?"
        params.append(operator_id)
    
    query += " ORDER BY created_date DESC"
    
    c.execute(query, params)
    return [SupportTicket(row[0]) for row in c.fetchall()]

def get_user_tickets(user_id):
    """Получить тикеты пользователя"""
    return get_tickets_list(user_id=user_id)

def get_open_tickets():
    """Получить открытые тикеты"""
    return get_tickets_list(status=0)

def get_closed_tickets():
    """Получить закрытые тикеты"""
    return get_tickets_list(status=1)

def create_ticket(user_id, subject, message):
    """Создать новый тикет"""
    created_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    c.execute(
        "INSERT INTO support_tickets (user_id, subject, message, status, created_date) VALUES (?, ?, ?, 0, ?)",
        [user_id, subject, message, created_date]
    )
    conn.commit()
    
    # Получаем ID созданного тикета
    c.execute("SELECT last_insert_rowid()")
    ticket_id = c.fetchone()[0]
    return SupportTicket(ticket_id)

def does_ticket_exist(ticket_id):
    """Проверить существование тикета"""
    c.execute("SELECT COUNT(*) FROM support_tickets WHERE id=?", [ticket_id])
    return c.fetchone()[0] > 0

def get_tickets_count(status=None):
    """Получить количество тикетов"""
    if status is not None:
        c.execute("SELECT COUNT(*) FROM support_tickets WHERE status=?", [status])
    else:
        c.execute("SELECT COUNT(*) FROM support_tickets")
    return c.fetchone()[0]

def get_open_tickets_count():
    """Получить количество открытых тикетов"""
    return get_tickets_count(status=0)

# Инициализация таблицы при импорте модуля
def init_support_tickets_table():
    """Создать таблицу тикетов если не существует"""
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
    conn.commit()

# Инициализируем таблицу при импорте
try:
    init_support_tickets_table()
except Exception as e:
    print(f"Ошибка инициализации таблицы тикетов: {e}")