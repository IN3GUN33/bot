import sqlite3
from aiogram import Bot
from settings import Settings

_settings = Settings()
_bot = Bot(token=_settings.get_token())

def _get_admin_ids():
    conn = sqlite3.connect("data.db")
    try:
        c = conn.cursor()
        c.execute("SELECT user_id FROM users WHERE is_admin=1")
        return [row[0] for row in c.fetchall()]
    finally:
        conn.close()

async def notify_admins(text: str):
    for uid in _get_admin_ids():
        try:
            await _bot.send_message(chat_id=uid, text=text)
        except Exception:
            # Silently ignore delivery errors; optional logging could be added here
            pass
