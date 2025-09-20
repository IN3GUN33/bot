# Repository Guidelines

## Project Structure & Module Organization

- **`src/`** - Main application code with modular architecture
- **`tests/`** - Unit tests for core functionality  
- **`images/`** - Product image storage directory
- **`backups/`** - Database backup storage
- **`DOCS/`** - Documentation and assets
- **Root files**: `config.ini` (settings), `data.db` (SQLite database), `requirements.txt`, `Dockerfile`

## Build, Test, and Development Commands

```bash
# Install dependencies
python3 -m pip install -r requirements.txt

# Initialize database and configuration
python3 installer.py

# Run the bot
python3 src/main.py

# Run tests
python3 -m pytest tests/

# Docker deployment
docker run -d -e MAIN_ADMIN_ID='your_telegram_id' -e TELEGRAM_TOKEN='your_token' w1png/shop-telegram-bot
```

## Coding Style & Naming Conventions

- **Indentation**: 4 spaces (Python standard)
- **File naming**: Snake_case for modules (`user.py`, `text_templates.py`)
- **Class naming**: PascalCase (`User`, `Item`, `Category`)
- **Function/variable naming**: Snake_case (`get_user_list()`, `item_id`)
- **Database**: SQLite with simple table structures, no ORM

## Testing Guidelines

- **Framework**: Python unittest
- **Test files**: `test_*.py` in `tests/` directory
- **Running tests**: `python3 -m pytest tests/` or `python3 -m unittest`
- **Coverage**: Focus on core business logic (User, Item, Order classes)

## Commit & Pull Request Guidelines

- **Commit format**: Descriptive messages in Russian (project language)
- **Branch naming**: Feature branches recommended for new functionality
- **Database changes**: Always include migration logic in installer.py
- **Configuration**: Never commit real tokens or sensitive data

---

# Repository Tour

## 🎯 What This Repository Does

This repository contains a comprehensive Telegram bot for e-commerce automation, designed to help small businesses create automated online shops through Telegram. The bot provides complete shop management, order processing, user administration, and analytics capabilities.

**Key responsibilities:**
- Automated product catalog management with categories and inventory
- Order processing with cart system and status tracking  
- User role management (customers, managers, administrators)
- City-based product availability and delivery options
- Statistics and analytics with visual charts
- Complete admin panel for shop configuration

---

## 🏗️ Architecture Overview

### System Context
```
[Telegram Users] → [Bot API] → [Telegram Shop Bot] → [SQLite Database]
                                        ↓
                               [File System (Images/Backups)]
```

### Key Components
- **Bot Handler** (`src/main.py`) - Main entry point with message/callback routing
- **User Management** (`src/user.py`) - User roles, profiles, cart management
- **Product System** (`src/item.py`, `src/category.py`) - Inventory and catalog management
- **Order Processing** (`src/order.py`) - Order lifecycle and status tracking
- **Location System** (`src/city.py`, `src/availability.py`) - Geographic availability
- **Admin Interface** (`src/markups.py`) - UI generation and navigation
- **Configuration** (`src/settings.py`) - Bot settings and customization

### Data Flow
1. **User Interaction**: Telegram messages/callbacks received via aiogram dispatcher
2. **State Management**: FSM (Finite State Machine) handles multi-step conversations
3. **Business Logic**: Core modules process requests and update database
4. **Response Generation**: Markup generators create appropriate UI responses
5. **Database Persistence**: SQLite stores all state and business data

---

## 📁 Project Structure [Partial Directory Tree]

```
tg bot/
├── src/                        # Main application code
│   ├── main.py                 # Bot entry point and message handlers
│   ├── user.py                 # User management and authentication
│   ├── item.py                 # Product/inventory management
│   ├── category.py             # Product categorization
│   ├── order.py                # Order processing and tracking
│   ├── city.py                 # Location management
│   ├── availability.py         # City-based product availability
│   ├── settings.py             # Configuration management
│   ├── markups.py              # UI/keyboard generation
│   ├── state_handler.py        # FSM state definitions
│   ├── text_templates.py       # Message templates
│   ├── stats.py                # Analytics and chart generation
│   ├── search.py               # Product search functionality
│   ├── commands.py             # Custom command management
│   └── notifications.py        # Admin notification system
├── tests/                      # Unit tests
│   ├── test_item.py           # Product management tests
│   └── utils.py               # Test utilities
├── images/                     # Product image storage
├── backups/                    # Database backup storage
├── DOCS/                       # Documentation assets
├── config.ini                  # Bot configuration (excluded from git)
├── data.db                     # SQLite database (excluded from git)
├── requirements.txt            # Python dependencies
├── installer.py               # Database initialization script
├── Dockerfile                 # Container deployment
├── start.sh                   # Linux startup script
└── start.cmd                  # Windows startup script
```

### Key Files to Know

| File | Purpose | When You'd Touch It |
|------|---------|---------------------|
| `src/main.py` | Bot entry point and message routing | Adding new commands or handlers |
| `src/user.py` | User management and roles | Modifying user permissions or cart logic |
| `src/item.py` | Product management | Changing product attributes or inventory |
| `config.ini` | Bot configuration | Adjusting shop settings or API tokens |
| `installer.py` | Database schema setup | Adding new tables or modifying schema |
| `requirements.txt` | Python dependencies | Adding new libraries |
| `src/markups.py` | UI keyboard generation | Modifying bot interface or navigation |
| `src/text_templates.py` | Message templates | Changing bot text or adding new messages |
| `Dockerfile` | Container deployment | Modifying deployment configuration |

---

## 🔧 Technology Stack

### Core Technologies
- **Language:** Python 3.10+ - Chosen for rapid development and rich ecosystem
- **Framework:** aiogram 2.25.1 - Async Telegram Bot API framework
- **Database:** SQLite - Lightweight, file-based database for simple deployment
- **Containerization:** Docker - Reproducible deployment environment

### Key Libraries
- **aiogram** - Telegram Bot API framework with FSM support
- **matplotlib** - Chart generation for analytics dashboard
- **captcha** - CAPTCHA verification for order security
- **configparser** - INI-based configuration management
- **sqlite3** - Database connectivity (Python standard library)

### Development Tools
- **unittest** - Testing framework for core business logic
- **Docker** - Containerization for production deployment
- **Git** - Version control (with .gitignore for sensitive data)

---

## 🌐 External Dependencies

### Required Services
- **Telegram Bot API** - Core messaging platform, requires bot token from @BotFather
- **File System** - Local storage for product images and database backups

### Optional Integrations
- **Docker Registry** - For containerized deployment (w1png/shop-telegram-bot image available)

### Environment Variables

```bash
# Required for Docker deployment
TELEGRAM_TOKEN=          # Bot token from @BotFather
MAIN_ADMIN_ID=          # Telegram user ID of main administrator

# Optional
DEBUG=                  # Enable debug logging (0/1)
```

---

## 🔄 Common Workflows

### User Registration and Shopping
1. **User starts bot** → Automatic registration in database with basic role
2. **Browse catalog** → Select city → Choose order type → View categories/products
3. **Add to cart** → Manage quantities → Proceed to checkout
4. **Place order** → Optional CAPTCHA → Order confirmation → Status tracking

**Code path:** `main.py` → `user.py` → `item.py`/`category.py` → `order.py`

### Admin Product Management
1. **Access admin panel** → Authenticate admin role → Navigate to item management
2. **Create category** → Add products → Set prices and descriptions → Upload images
3. **Configure availability** → Set city-specific availability → Define order types
4. **Monitor orders** → Update status → Communicate with customers

**Code path:** `main.py` → `markups.py` → `item.py`/`category.py` → `availability.py`

### Order Processing Workflow
1. **Order placed** → Stored in database with "Processing" status
2. **Manager review** → Status updated to "Delivery" → Customer notified
3. **Order completion** → Status updated to "Done" → Analytics updated

**Code path:** `order.py` → `notifications.py` → `stats.py`

---

## 📈 Performance & Scale

### Performance Considerations
- **Database:** SQLite suitable for small-medium shops (thousands of products/orders)
- **Images:** File-based storage with cleanup utilities for unused images
- **Memory:** Aiogram MemoryStorage for FSM states (resets on restart)

### Monitoring
- **Debug Mode:** Comprehensive logging of all user interactions and system calls
- **Analytics:** Built-in charts for registration and order statistics
- **Backup System:** Automated daily backups with cleanup utilities

---

## 🚨 Things to Be Careful About

### 🔒 Security Considerations
- **Admin Access:** Role-based permissions with main admin protection
- **Token Security:** Never commit bot tokens to version control
- **CAPTCHA:** Optional verification system for order placement
- **File Access:** Image uploads restricted to specific directory

### Database Management
- **Backup Strategy:** Regular backups recommended before major changes
- **Schema Changes:** Always update installer.py for new table structures
- **Data Cleanup:** Built-in utilities for removing unused images and old backups

### Deployment Notes
- **Environment Setup:** Virtual environment recommended for development
- **Docker Deployment:** Preferred method for production with environment variables
- **File Permissions:** Ensure write access to images/, backups/, and database files

*Updated at: 2024-12-19 UTC*