import sqlite3

conn = sqlite3.connect("data.db")
c = conn.cursor()

# Ensure table exists
c.execute(
    """
    CREATE TABLE IF NOT EXISTS cities (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE
    )
    """
)
conn.commit()

# Seed default cities once (if table is empty)
def seed_default_cities(defaults=None):
    defaults = defaults or ["Москва", "Химки"]
    try:
        c.execute("SELECT COUNT(*) FROM cities")
        count = c.fetchone()[0]
        if count == 0:
            c.executemany("INSERT INTO cities(name) VALUES(?)", [(name,) for name in defaults])
            conn.commit()
    except Exception:
        pass

# Execute seeding at import time (idempotent)
seed_default_cities()


class City:
    def __init__(self, city_id):
        self.id = int(city_id)

    def __repr__(self):
        return f"[{self.get_id()}] {self.get_name()}"

    def get_id(self):
        return self.id

    def __clist(self):
        c.execute("SELECT * FROM cities WHERE id=?", [self.get_id()])
        return list(c)[0]

    def get_name(self):
        return self.__clist()[1]

    def set_name(self, value):
        c.execute("UPDATE cities SET name=? WHERE id=?", [value, self.get_id()])
        conn.commit()

    def delete(self):
        c.execute("DELETE FROM cities WHERE id=?", [self.get_id()])
        conn.commit()


def get_city_list():
    c.execute("SELECT * FROM cities")
    return list(map(City, [row[0] for row in list(c)]))


def create_city(name):
    c.execute("INSERT INTO cities(name) VALUES(?)", [name])
    conn.commit()
