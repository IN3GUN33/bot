from settings import Settings

settings = Settings()

line_separator = "➖➖➖➖➖"


# Multiple lines
def get_profile_template(user):
    return f"{line_separator}\n📝 id: {user.get_id()}\n📈 Кол-во заказов: {len(user.get_orders())}\n📅 Дата регистрации: {user.get_register_date_string()}\n{line_separator}"

def get_faq_template(shop_name):
    return f"{line_separator}\nℹ️ FAQ магазина {shop_name}\n{line_separator}"

def get_categories_template():
    return f"{line_separator}\n🛍️ Категории\n{line_separator}"

def get_category_was_created_successfuly(cat_name):
    return f"Категория {cat_name} была успешно создана."

def get_category_data(cat):
    return f"{line_separator}\nID: {cat.get_id()}\nНазвание: {cat.get_name()}\n{line_separator}"

def get_item_card(item=None, name=None, price=None, desc=None, amount=None):
    if item:
        name = item.get_name()
        price = item.get_price()
        desc = item.get_desc()
        amount = item.get_amount()
        
    return f"{line_separator}\n{name} - {'{:.2f}'.format(price)} руб.\nВ наличии: {amount} шт.\n{line_separator}\n{desc}"

def get_order_confirmation_template(item_amount_dict, cart_price, home_adress, additional_message):
    item_amount_dict_formatted = '\n'.join([f'\t· {item[0].get_name()} - {item[1]} шт.' for item in item_amount_dict])
    home_adress_line = f"Адрес доставки: {home_adress}\n" if home_adress and home_adress != "None" else ""
    additional_line = f"Комментарий к заказу: {additional_message}\n" if additional_message and additional_message != "None" else ""
    return f"{line_separator}\nТовары:\n{item_amount_dict_formatted}\nСумма: {cart_price}руб.\n{home_adress_line}{additional_line}{line_separator}\nВы уверены, что хотите оформить заказ?"
    
def get_order_template(order):
    item_list_amount_formatted = '\n'.join([f'\t· {item[0].get_name()} - {item[1]} шт.' for item in order.get_item_list_amount()])
    home_adress = f"Адрес доставки: {order.get_home_adress()}\n" if order.get_home_adress() and order.get_home_adress() != "None" else ""
    
    # Информация об оплате
    payment_method_text = "💳 Карта РФ" if order.get_payment_method() == "card" else "📱 СБП"
    payment_info = f"Способ оплаты: {payment_method_text}\n"
    
    if order.is_payment_confirmed():
        payment_status = f"Статус оплаты: ✅ Подтверждена"
        if order.get_payment_date():
            payment_status += f" ({order.get_payment_date()})"
        payment_status += "\n"
    elif order.get_payment_receipt_id():
        payment_status = "Статус оплаты: ⏳ Ожидает подтверждения\n"
    else:
        payment_status = "Статус оплаты: ❌ Не оплачен\n"
    
    return f"{line_separator}\nID заказа: {order.get_order_id()}\nID пользователя: {order.get_user_id()}\nТовары:\n{item_list_amount_formatted}\nСумма: {order.get_item_list_price()}руб.\n{home_adress}{payment_info}{payment_status}Комментарий к заказу: {order.get_additional_message()}\nСтатус заказа: {order.get_status_string()}\nДата: {order.get_date_string()}\n{line_separator}"

# Single phrases
# /start
admin_panel = "🔴 Админ панель"
faq = "ℹ️ FAQ"
profile = "📁 Профиль"
catalogue = "🗄️ Каталог"
cart = "🛒 Корзина"
support = "☎️ Поддержка"

# Admin panel tabs
item_management = "📦 Управление товаром"
user_management = "🧍 Управление пользователями"
shop_stats = "📈 Статистика магазина (BETA)"
bot_settings = "⚙ Настройки бота"

# FAQ
contacts = "📞 Контакты"
refund = "📜 Правила магазина"

# Payment/requisites
payment_requisites = "💳 Реквизиты для оплаты"
requisites_management = "💳 Управление реквизитами"
choose_payment_method = "💳 Выберите способ оплаты"
card_payment = "💳 Карта РФ"
sbp_payment = "📱 СБП"
upload_receipt = "📄 Прикрепить чек"
confirm_payment = "✅ Подтвердить оплату"
reject_payment = "❌ Отклонить оплату"
payment_confirmed = "✅ Оплата подтверждена"
payment_rejected = "❌ Оплата отклонена"
waiting_payment_confirmation = "⏳ Ожидает подтверждения оплаты"

# Profile
my_orders = "📂 Мои заказы"
cancel_order = "❌ Отменить заказ"
restore_order = "✅ Восстановить заказ"
my_support_tickets = "🙋 Мои тикеты в поддержку"
enable_notif = "🔔Включить оповещения о заказах"
disable_notif = "🔕Выключить оповещения о заказах"

# Support
create_support_ticket = "🎟️ Создать обращение"
view_support_tickets = "📂 Мои обращения"
support_ticket_created = "✅ Обращение создано"
support_ticket_closed = "✅ Обращение закрыто"
open_tickets = "🟢 Открытые обращения"
closed_tickets = "🔴 Закрытые обращения"
close_ticket = "❌ Закрыть обращение"
reopen_ticket = "🔄 Переоткрыть обращение"

# Catalogue / Item / Cart
search = "🔍 Найти"
add_to_cart = "🛒 Добавить в корзину"
cart_is_empty = "Корзина пуста."
pickup = "✅Самовывоз"
def delivery_on(price): return f"✅ Доставка - {price}руб."
def delivery_off(price): return f"❌ Доставка - {price}руб."
cart_checkout = "Оформить заказ"
clear_cart = "Очистить корзину"
processing = "Обрабатывается"
delivery = "Ожидает доставки"
done = "Готов"
cancelled = "Отменён"

# Item management
add_cat = "🛍️ Добавить категорию"
add_item = "🗃️ Добавить товар"
add_item_choose_order_type = "Выберите тип заказа для нового товара"
edit_cat = "✏️ Редактировать категорию"
edit_item = "✏️ Редактировать товар"
change_name = "📋 Изменить название"
change_image = "🖼️ Изменить изображение"
hide_image = "🙈 Скрыть изображение"
show_image = "🐵 Показать изображение"
change_desc = "📝 Изменить описание"
change_price = "🏷️ Изменить цену"
change_item_cat = "🛍️ Изменить категорию"
change_stock = "📦 Изменить кол-во"

# User management
user_profile = "📁Профиль пользователя"
notify_everyone = "🔔Оповещение всем пользователям"
orders = "📁 Заказы"
remove_manager_role = "🧑‍💼 Убрать роль оператора"
add_manager_role = "🧑‍💼 Назначить оператором"
remove_admin_role = "🔴 Убрать роль администратора"
add_admin_role = "🔴 Сделать администратором"
def change_order_status(status): return f"Изменить статус на \"{status}\""

# Shop stats
registration_stats = "👥Статистика регистраций"
order_stats = "📦Статистика заказов"
all_time = "За всё время"
monthly = "За последние 30 дней"
weekly = "За последние 7 дней"
daily = "За последние 24 часа"

# Shop settings
main_settings = "🛠️ Основные настройки"
item_settings = "🗃️ Настройки товаров"
additional_settings = "📖 Дополнительные настройки"
custom_commands = "📖 Команды"
add_admin_by_id = "🔴 Добавить администратора по ID"
add_manager_by_id = "🧑‍💼 Добавить оператора по ID"
add_command = "📝 Добавить команду"
clean_logs = "📖 Очистить логи"
clean_logs_text = "⚠️ Вы уверены, что хотите очистить логи? Они будут удалены без возможности восстановления!\n(Логи за сегодняшний день не будут удалены)"
backups = "💾 Резервное копирование"
update_backup = "🔄 Обновить резервную копию"
load_backup = "💿 Загрузить резервную копию"
clean_backups = "🧹 Очистка резервных копий"
system_settings = "💻 Система"
clean_images = "🗑️ Удалить неиспользуемые изображения"
clean_images_text = "⚠️ Вы уверены, что хотите удалить неспользуемые изображения? Они будут удалены без возможности восстановления!"
clean_database = "📚 Очистить базу данных"
clean_database_text = "⚠️ Вы уверены, что хотите очистить базу данных? Все данные будут удалены без возможности восстановления!"
reset_settings = "⚙️ Сбросить настройки"
resert_settings_text = "⚠️ Вы уверены, что хотите сбросить настройки? Все данные будут удалены без возможности восстановления!"
disable_item_image = "✅ Картинки товаров"
enable_item_image = "❌ Картинки товаров"
checkout_settings = "💳 Настройки оформления заказа"
stats_settings = "📈 Настройки статистики"
graph_color = "🌈 Цвет графика"
border_width = "🔲 Ширина обводки"
title_font_size = "ℹ️ Размер названия графика"
axis_font_size = "↔️Размер текста для осей"
tick_font_size = "🔢Размер текста для делений"
unavailable = "⛔️"
minus = "➖"
plus = "➕"
enable_sticker = "❌ Стикер в приветствии"
disable_sticker = "✅ Стикер в приветствии"
# enable_phone_number removed per requirements
# disable_phone_number removed per requirements
enable_delivery = "❌ Доставка"
disable_delivery = "✅ Доставка"
def delivery_price(price): return f"🚚 Стоимость доставки: {price}руб."
enable_captcha = "❌ CAPTCHA при заказе"
disable_captcha = "✅ CAPTCHA при заказе"
enable_debug = "❌ Режим отладки"
disable_debug = "✅ Режим отладки"

# Manager tab
view_order = "📂 Посмотреть заказ"
message_user = "✉️ Написать клиенту"
open_dialogues = "💬 Диалоги с клиентами"

# Misc buttons
skip = "⏭ Пропустить"
back = "🔙 Назад"
confirm = "✅ Да"
deny = "❌ Нет"
error = "Произошла ошибка!"
or_press_back = "или нажмите на кнопку \"Назад\"."
hide = "🙈 Скрыть"
show = "🐵 Показать"
delete = "❌ Удалить"
reset = "❌ Сбросить"

if __name__ == "__main__":
    print(delivery_on)
