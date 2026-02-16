from flask import Blueprint

cats_bp = Blueprint('cats', __name__)

@cats_bp.route('/cats')
def cats_home():
    return "<h1>Всё о кошках</h1><p><a href='/cats/breeds'>Породы кошек</a> | <a href='/cats/care'>Уход за кошками</a> | <a href='/'>На главную</a></p>"

@cats_bp.route('/cats/breeds')
def cat_breeds():
    return "<h1>Породы кошек</h1><ul><li>Сиамская</li><li>Британская</li><li>Мейн-кун</li></ul><p><a href='/cats'>Назад к кошкам</a></p>"

@cats_bp.route('/cats/care')
def cat_care():
    return "<h1>Уход за кошками</h1><p>Кормление, гигиена, игры...</p><p><a href='/cats'>Назад к кошкам</a></p>"