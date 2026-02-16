from flask import Blueprint

# Создаём блюпринт с именем 'main' и указываем, что шаблоны (если понадобятся) будут в папке templates
main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return "<h1>Добро пожаловать в энциклопедию животных!</h1><p>Выберите раздел: <a href='/cats'>Кошки</a> | <a href='/dogs'>Собаки</a></p>"

@main_bp.route('/main')
def main_page():
    return "Это главная страница (альтернативный маршрут)"