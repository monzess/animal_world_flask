from flask import Blueprint

dogs_bp = Blueprint('dogs', __name__)

@dogs_bp.route('/dogs')
def dogs_home():
    return "<h1>Всё о собаках</h1><p><a href='/dogs/breeds'>Породы собак</a> | <a href='/dogs/training'>Дрессировка</a> | <a href='/'>На главную</a></p>"

@dogs_bp.route('/dogs/breeds')
def dog_breeds():
    return "<h1>Породы собак</h1><ul><li>Лабрадор</li><li>Немецкая овчарка</li><li>Такса</li></ul><p><a href='/dogs'>Назад к собакам</a></p>"

@dogs_bp.route('/dogs/training')
def dog_training():
    return "<h1>Дрессировка собак</h1><p>Основные команды, советы кинологов...</p><p><a href='/dogs'>Назад к собакам</a></p>"