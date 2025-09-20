#!/usr/bin/env bash
# Robust launcher for the Telegram shop bot
set -e

clear || true

echo "Starting the bot..."

# 1) Pick an available Python (prefer local venv, then 3.11/3.10, fallback to python3/python)
PYTHON_BIN=""
if [ -x ".venv/bin/python" ]; then
  PYTHON_BIN=".venv/bin/python"
else
  for p in python3.11 python3.10 python3 python; do
    if command -v "$p" >/dev/null 2>&1; then
      PYTHON_BIN="$p"
      break
    fi
  done
fi

if [ -z "$PYTHON_BIN" ]; then
  echo "Python 3.10+ not found. Please install Python 3.10 or newer."
  exit 1
fi

# 2) Ensure pip exists; then install dependencies
if [ -f requirements.txt ]; then
  PIP_CMD=""
  if "$PYTHON_BIN" -m pip --version >/dev/null 2>&1; then
    PIP_CMD="$PYTHON_BIN -m pip"
  else
    echo "pip not found for $PYTHON_BIN. Attempting to bootstrap with ensurepip..."
    "$PYTHON_BIN" -m ensurepip --upgrade >/dev/null 2>&1 || true
    if "$PYTHON_BIN" -m pip --version >/dev/null 2>&1; then
      PIP_CMD="$PYTHON_BIN -m pip"
    elif command -v pip3 >/dev/null 2>&1; then
      PIP_CMD="pip3"
    elif command -v pip >/dev/null 2>&1; then
      PIP_CMD="pip"
    fi
  fi

  if [ -n "$PIP_CMD" ]; then
    echo "Installing/updating dependencies from requirements.txt using: $PIP_CMD"
    $PIP_CMD install --upgrade pip >/dev/null 2>&1 || true
    # Detect if $PYTHON_BIN runs inside a virtualenv (even if VIRTUAL_ENV is not exported)
    IN_VENV=0
    if [ "$PYTHON_BIN" = ".venv/bin/python" ]; then
      IN_VENV=1
    else
      if [ "$($PYTHON_BIN - <<'PY'
import sys
print('1' if sys.prefix != sys.base_prefix else '0')
PY
)" = "1" ]; then
        IN_VENV=1
      fi
    fi
    if [ "$IN_VENV" -eq 1 ]; then
      # Never use --user inside virtualenv
      $PIP_CMD install -r requirements.txt || true
    else
      $PIP_CMD install --user -r requirements.txt || $PIP_CMD install -r requirements.txt || true
    fi
  else
    echo "pip is unavailable. Skipping dependency installation. You may need to install pip (e.g. apt install python3-pip)."
  fi
fi

# 2.5) Load environment variables from .env if present
if [ -f .env ]; then
  echo "Loading environment from .env"
  set -a
  # shellcheck disable=SC1091
  . ./.env
  set +a
fi

# 3) First-run setup: create config.ini, data.db and folders
NEED_SETUP=0
[ ! -f config.ini ] && NEED_SETUP=1
[ ! -f data.db ] && NEED_SETUP=1

if [ "$NEED_SETUP" -eq 1 ]; then
  echo "Initial setup: config.ini and/or data.db not found. Running installer..."
  if [ -n "$TELEGRAM_TOKEN" ] && [ -n "$MAIN_ADMIN_ID" ]; then
    echo "Detected TELEGRAM_TOKEN and MAIN_ADMIN_ID in environment. Running non-interactive installer..."
    # Some installer logic exits early if images/ exists. Ensure it's absent during first run.
    IMAGES_WAS_PRESENT=0
    if [ -d images ]; then
      IMAGES_WAS_PRESENT=1
      mv images images._pre_install 2>/dev/null || true
    fi
    "$PYTHON_BIN" installer.py --nointeract || true
    # Restore images folder if we moved it
    if [ "$IMAGES_WAS_PRESENT" -eq 1 ]; then
      rm -rf images 2>/dev/null || true
      mv images._pre_install images 2>/dev/null || true
    fi

    # Fallback: if installer didn't create files (due to its do_files_exist logic), create them here
    if [ ! -f config.ini ]; then
      echo "Installer didn't create config.ini; generating from environment..."
      cat > config.ini <<EOF
[main_settings]
token = ${TELEGRAM_TOKEN}
mainadminid = ${MAIN_ADMIN_ID}
debug = 0

[shop_settings]
name = Название магазина
greeting = Добро пожаловать!
refundpolicy = Текст для вкладки "Политика возврата"
contacts = Текст для вкладки "Контакты"
enableimage = 1
enablesticker = 0
enablephonenumber = 0
enabledelivery = 0
delivery_price = 0.0
enablecaptcha = 1

[stats_settings]
barcolor = 3299ff
borderwidth = 1
titlefontsize = 20
axisfontsize = 12
tickfontsize = 8
EOF
    fi
    if [ ! -f data.db ]; then
      echo "Installer didn't create data.db; creating..."
      "$PYTHON_BIN" - <<'PY'
from installer import create_db
create_db()
PY
    fi
  else
    if [ -t 0 ]; then
      echo "Running interactive installer. You will be prompted for bot token and main admin (your Telegram) ID."
      "$PYTHON_BIN" installer.py
    else
      echo "ERROR: No config.ini/data.db and no interactive TTY."
      echo "Please either:"
      echo "  - export TELEGRAM_TOKEN=\"<bot_token>\" MAIN_ADMIN_ID=\"<your_telegram_id>\" and rerun ./start.sh, or"
      echo "  - run 'python3 installer.py' interactively to create config.ini and data.db, or"
      echo "  - manually create config.ini with [main_settings] token and mainadminid."
      exit 2
    fi
  fi
fi

# Ensure required directories exist
mkdir -p images backups

# 3.5) Ensure required tables exist in data.db
"$PYTHON_BIN" - <<'PY'
import sqlite3
conn = sqlite3.connect('data.db')
c = conn.cursor()
# Create tables if they do not exist
c.execute('''CREATE TABLE IF NOT EXISTS "cats" (
    "id" INTEGER,
    "name" TEXT NOT NULL,
    PRIMARY KEY("id")
)''')

c.execute('''CREATE TABLE IF NOT EXISTS "items" (
    "id" INTEGER,
    "name" TEXT NOT NULL,
    "price" FLOAT NOT NULL,
    "cat_id" INTEGER NOT NULL,
    "desc" TEXT,
    "active" INTEGER,
    "amount" INTEGER,
    "image_id" INTEGER,
    "hide_image" INTEGER,
    PRIMARY KEY("id")
)''')

c.execute('''CREATE TABLE IF NOT EXISTS "orders" (
    "order_id" INTEGER,
    "user_id" INTEGER,
    "item_list" TEXT,
    "email_adress" TEXT,
    "phone_number" TEXT,
    "home_adress" TEXT,
    "additional_message" TEXT,
    "date" TEXT,
    "status" INTEGER
)''')

c.execute('''CREATE TABLE IF NOT EXISTS "users" (
    "user_id" INTEGER NOT NULL,
    "is_admin" INTEGER,
    "is_manager" INTEGER,
    "notification" INTEGER,
    "date_created" TEXT,
    "cart" TEXT,
    "cart_delivery" INTEGER
)''')

c.execute('''CREATE TABLE IF NOT EXISTS "commands" (
    "id" INTEGER NOT NULL,
    "command" TEXT,
    "response" TEXT,
    PRIMARY KEY("id")
)''')

conn.commit()
conn.close()
PY

# 4) Run the bot
exec "$PYTHON_BIN" src/main.py
