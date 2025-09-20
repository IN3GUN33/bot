import sqlite3

conn = sqlite3.connect("data.db")
c = conn.cursor()

# Ensure table exists
c.execute(
    """
    CREATE TABLE IF NOT EXISTS item_availability (
        item_id INTEGER NOT NULL,
        city_id INTEGER NOT NULL,
        order_type INTEGER NOT NULL,
        PRIMARY KEY (item_id, city_id, order_type)
    )
    """
)
conn.commit()


def is_available(item_id: int, city_id: int, order_type: int) -> bool:
    if city_id is None or order_type is None:
        return False
    c.execute(
        "SELECT 1 FROM item_availability WHERE item_id=? AND city_id=? AND order_type=?",
        [item_id, city_id, order_type],
    )
    return c.fetchone() is not None


def set_available(item_id: int, city_id: int, order_type: int, available: bool) -> None:
    if available:
        try:
            c.execute(
                "INSERT OR IGNORE INTO item_availability(item_id, city_id, order_type) VALUES(?,?,?)",
                [item_id, city_id, order_type],
            )
            conn.commit()
        except Exception:
            pass
    else:
        c.execute(
            "DELETE FROM item_availability WHERE item_id=? AND city_id=? AND order_type=?",
            [item_id, city_id, order_type],
        )
        conn.commit()


def get_city_availability_for_item(item_id: int):
    """Returns dict {city_id: (ready_bool, delivery_bool)}"""
    c.execute(
        "SELECT city_id, order_type FROM item_availability WHERE item_id=?",
        [item_id],
    )
    rows = c.fetchall()
    result = {}
    for city_id, order_type in rows:
        ready, delivery = result.get(city_id, (False, False))
        if order_type == 0:
            ready = True
        elif order_type == 1:
            delivery = True
        result[city_id] = (ready, delivery)
    return result


def delete_city_refs(city_id: int):
    c.execute("DELETE FROM item_availability WHERE city_id=?", [city_id])
    conn.commit()
