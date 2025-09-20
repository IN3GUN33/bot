import sqlite3
from datetime import datetime
import item as itm
import text_templates as tt
from settings import Settings
import payment_requisites

settings = Settings()

conn = sqlite3.connect("data.db")
c = conn.cursor()

# Cache columns mapping for flexible indexing
_COLUMNS_MAP = None

def _get_columns_map():
    global _COLUMNS_MAP
    if _COLUMNS_MAP is None:
        try:
            c.execute("PRAGMA table_info(orders)")
            rows = c.fetchall()
            _COLUMNS_MAP = {row[1]: row[0] for row in rows}
        except Exception:
            _COLUMNS_MAP = {}
    return _COLUMNS_MAP

# Ensure new payment-related columns exist in orders table
def _ensure_orders_columns():
    cols_to_add = [
        ("payment_method", "TEXT DEFAULT 'card'"),
        ("payment_receipt_id", "TEXT"),
        ("payment_confirmed", "INTEGER DEFAULT 0"),
        ("payment_confirmed_by", "INTEGER"),
        ("payment_date", "TEXT"),
    ]
    for col, coltype in cols_to_add:
        try:
            c.execute(f"ALTER TABLE orders ADD COLUMN {col} {coltype}")
            conn.commit()
        except Exception:
            # Column likely exists – ignore
            pass

# Run migration on import
try:
    _ensure_orders_columns()
except Exception:
    pass

class Order:
    def __init__(self, id):
        self.id = id
        
    def __repr__(self):
        return f"{self.get_order_id()}"
    
    def get_order_id(self):
        return self.id
    
    def __clist(self):
        c.execute(f"SELECT * FROM orders WHERE order_id=?", [self.get_order_id()])
        return list(c)[0]
    
    def get_user_id(self):
        m = _get_columns_map()
        idx = m.get('user_id', 1)
        return self.__clist()[idx]
    
    def get_item_list_raw(self):
        m = _get_columns_map()
        idx = m.get('item_list', 2)
        return self.__clist()[idx]
    
    def get_item_list(self):
        return list(map(itm.Item, [item_id for item_id in self.get_item_list_raw().split(",")]))
    
    def get_item_list_amount(self):
        cart = [item.get_id() for item in self.get_item_list()]
        return [[itm.Item(item_id), cart.count(item_id)] for item_id in set(cart)]
    
    def get_item_list_price(self):
        base = sum([item_and_price[0].get_price() * item_and_price[1] for item_and_price in self.get_item_list_amount()])
        ha = self.get_home_adress()
        delivery_fee = float(settings.get_delivery_price()) if ha not in (None, "None", "") else 0
        return base + delivery_fee
    
    def set_item_list(self, value):
        c.execute(f"UPDATE orders SET item_list=? WHERE order_id=?", [value, self.get_order_id()])
        conn.commit()
    
    def get_home_adress(self):
        m = _get_columns_map()
        idx = m.get('home_adress', 5)
        try:
            return self.__clist()[idx]
        except Exception:
            return None
    
    def set_home_adress(self, value):
        c.execute(f"UPDATE orders SET home_adress=? WHERE order_id=?", [value, self.get_order_id()])
        conn.commit()
    
    def get_additional_message(self):
        m = _get_columns_map()
        idx = m.get('additional_message', 6)
        return self.__clist()[idx]
    
    def get_payment_method(self):
        """Получить метод оплаты"""
        try:
            return self.__clist()[9]  # payment_method
        except IndexError:
            return "card"  # дефолтное значение
    
    def set_payment_method(self, value):
        """Установить метод оплаты"""
        c.execute("UPDATE orders SET payment_method=? WHERE order_id=?", [value, self.get_order_id()])
        conn.commit()
    
    def get_payment_receipt_id(self):
        """Получить ID файла чека"""
        try:
            return self.__clist()[10]  # payment_receipt_id
        except IndexError:
            return None
    
    def set_payment_receipt_id(self, value):
        """Установить ID файла чека"""
        c.execute("UPDATE orders SET payment_receipt_id=? WHERE order_id=?", [value, self.get_order_id()])
        conn.commit()
    
    def is_payment_confirmed(self):
        """Проверить подтверждена ли оплата"""
        try:
            return self.__clist()[11] == 1  # payment_confirmed
        except IndexError:
            return False
    
    def set_payment_confirmed(self, value, operator_id=None):
        """Установить статус подтверждения оплаты"""
        payment_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S") if value else None
        c.execute(
            "UPDATE orders SET payment_confirmed=?, payment_confirmed_by=?, payment_date=? WHERE order_id=?",
            [1 if value else 0, operator_id, payment_date, self.get_order_id()]
        )
        conn.commit()
    
    def get_payment_confirmed_by(self):
        """Получить ID оператора, подтвердившего оплату"""
        try:
            return self.__clist()[12]  # payment_confirmed_by
        except IndexError:
            return None
    
    def get_payment_date(self):
        """Получить дату подтверждения оплаты"""
        try:
            return self.__clist()[13]  # payment_date
        except IndexError:
            return None
    
    def get_payment_requisites(self):
        """Получить реквизиты для оплаты"""
        return payment_requisites.get_formatted_requisites()
    
    def get_date(self):
        m = _get_columns_map()
        idx = m.get('date', 7)
        return datetime.strptime(self.__clist()[idx], "%Y-%m-%d %H:%M:%S")

    def get_date_string(self):
        m = _get_columns_map()
        idx = m.get('date', 7)
        return self.__clist()[idx]
    
    def get_status(self):
        m = _get_columns_map()
        idx = m.get('status', 8)
        return self.__clist()[idx]
    
    def get_status_string(self):
        return get_status_dict()[self.__clist()[8]]
    
    def set_status(self, value):
        c.execute(f"UPDATE orders SET status=? WHERE order_id=?", [value, self.get_order_id()])
        conn.commit()
    

def get_status_dict():
    return {
            0: tt.processing,
            1: tt.delivery,
            2: tt.done,
            -1: tt.cancelled,
        }


def get_order_list(status=None):
    if status is not None:
        c.execute(f"SELECT * FROM orders WHERE status=?", [status])
    else:
        c.execute(f"SELECT * FROM orders")
    return list(map(Order, [order[0] for order in list(c)]))


def does_order_exist(order_id):
    c.execute(f"SELECT * FROM orders WHERE order_id=?", [order_id])
    return len(list(c)) == 1
    

def create_order(order_id, user_id, item_list, additional_message, home_adress="None", payment_method="card"):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # Пытаемся вставить с новыми колонками (без email/phone)
    try:
        c.execute(
            "INSERT INTO orders (order_id, user_id, item_list, home_adress, additional_message, date, status, payment_method, payment_receipt_id, payment_confirmed, payment_confirmed_by, payment_date) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [order_id, user_id, item_list, home_adress, additional_message, now, 0, payment_method, None, 0, None, None]
        )
    except sqlite3.OperationalError:
        # Фоллбек для очень старых схем: без платежных колонок
        c.execute(
            "INSERT INTO orders (order_id, user_id, item_list, home_adress, additional_message, date, status) VALUES (?, ?, ?, ?, ?, ?, ?)",
            [order_id, user_id, item_list, home_adress, additional_message, now, 0]
        )
    conn.commit()
    return Order(order_id)