"""
Модуль для поддержания работы бота на Replit
Создает простой веб-сервер для пинга и мониторинга
"""

from flask import Flask, jsonify
import threading
import time
import os
from datetime import datetime

app = Flask(__name__)

# Статистика работы бота
bot_stats = {
    'start_time': datetime.now(),
    'status': 'starting',
    'last_ping': None,
    'ping_count': 0
}

@app.route('/')
def home():
    """Главная страница с информацией о боте"""
    uptime = datetime.now() - bot_stats['start_time']
    
    return f'''
    <html>
    <head>
        <title>Telegram Shop Bot - Status</title>
        <meta charset="utf-8">
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }}
            .container {{ background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
            .status {{ padding: 10px; border-radius: 5px; margin: 10px 0; }}
            .running {{ background: #d4edda; color: #155724; border: 1px solid #c3e6cb; }}
            .starting {{ background: #fff3cd; color: #856404; border: 1px solid #ffeaa7; }}
            .error {{ background: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }}
            h1 {{ color: #333; }}
            .info {{ background: #e3f2fd; padding: 15px; border-radius: 5px; margin: 10px 0; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🤖 Telegram Shop Bot</h1>
            
            <div class="status {bot_stats['status']}">
                <strong>Статус:</strong> {bot_stats['status'].upper()}
            </div>
            
            <div class="info">
                <h3>📊 Информация о работе:</h3>
                <p><strong>Время запуска:</strong> {bot_stats['start_time'].strftime('%Y-%m-%d %H:%M:%S')}</p>
                <p><strong>Время работы:</strong> {str(uptime).split('.')[0]}</p>
                <p><strong>Последний пинг:</strong> {bot_stats['last_ping'] or 'Нет'}</p>
                <p><strong>Количество пингов:</strong> {bot_stats['ping_count']}</p>
            </div>
            
            <div class="info">
                <h3>🔧 Управление:</h3>
                <p><a href="/ping">🏓 Пинг бота</a></p>
                <p><a href="/status">📈 JSON статус</a></p>
                <p><a href="/health">🏥 Проверка здоровья</a></p>
            </div>
            
            <div class="info">
                <h3>📝 Инструкции:</h3>
                <p>1. Убедитесь, что в Secrets добавлены TELEGRAM_TOKEN и MAIN_ADMIN_ID</p>
                <p>2. Бот автоматически создаст config.ini при первом запуске</p>
                <p>3. Используйте UptimeRobot или подобные сервисы для пинга /ping каждые 5 минут</p>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/ping')
def ping():
    """Эндпоинт для пинга бота"""
    bot_stats['last_ping'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    bot_stats['ping_count'] += 1
    
    return jsonify({
        'status': 'ok',
        'message': 'Bot is alive',
        'timestamp': bot_stats['last_ping'],
        'ping_count': bot_stats['ping_count']
    })

@app.route('/status')
def status():
    """Статус бота в JSON формате"""
    uptime = datetime.now() - bot_stats['start_time']
    
    return jsonify({
        'bot_status': bot_stats['status'],
        'start_time': bot_stats['start_time'].isoformat(),
        'uptime_seconds': int(uptime.total_seconds()),
        'uptime_human': str(uptime).split('.')[0],
        'last_ping': bot_stats['last_ping'],
        'ping_count': bot_stats['ping_count'],
        'environment': 'replit'
    })

@app.route('/health')
def health():
    """Проверка здоровья бота"""
    uptime = datetime.now() - bot_stats['start_time']
    
    # Проверяем, что бот работает больше 30 секунд
    if uptime.total_seconds() < 30:
        return jsonify({
            'status': 'starting',
            'healthy': False,
            'message': 'Bot is still starting up'
        }), 202
    
    # Проверяем, что был недавний пинг (в течение 10 минут)
    if bot_stats['last_ping']:
        last_ping_time = datetime.strptime(bot_stats['last_ping'], '%Y-%m-%d %H:%M:%S')
        time_since_ping = datetime.now() - last_ping_time
        
        if time_since_ping.total_seconds() > 600:  # 10 минут
            return jsonify({
                'status': 'warning',
                'healthy': True,
                'message': 'No recent pings, but bot is running'
            }), 200
    
    return jsonify({
        'status': 'healthy',
        'healthy': True,
        'message': 'Bot is running normally'
    }), 200

def update_bot_status(status):
    """Обновляет статус бота"""
    bot_stats['status'] = status

def run_flask():
    """Запускает Flask сервер"""
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=False)

def keep_alive():
    """Запускает веб-сервер в отдельном потоке"""
    print("🌐 Запуск веб-сервера для поддержания работы...")
    
    # Запускаем Flask в отдельном потоке
    server_thread = threading.Thread(target=run_flask)
    server_thread.daemon = True
    server_thread.start()
    
    print(f"✅ Веб-сервер запущен на порту {os.environ.get('PORT', 8080)}")
    print("🔗 Используйте URL вашего Replit для пинга бота")
    
    return server_thread

if __name__ == "__main__":
    keep_alive()
    
    # Держим основной поток активным
    try:
        while True:
            time.sleep(60)
            print(f"⏰ Бот работает: {datetime.now().strftime('%H:%M:%S')}")
    except KeyboardInterrupt:
        print("🛑 Остановка сервера...")