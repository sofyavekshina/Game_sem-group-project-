"""
Модуль для работы с путями и перемещением
"""
from baselogic.math import Vector2, Vector2Int
from moving import g_field

def request(req_type, **kwargs):
    """
    Функция для запроса путей и маршрутов
    
    Args:
        req_type (str): Тип запроса ('path', 'new', 'finish')
        **kwargs: Дополнительные аргументы запроса
    
    Returns:
        Результат запроса в зависимости от типа
    """
    if req_type == "path":
        start = kwargs.get('start')
        finish = kwargs.get('finish')
        if start and finish:
            # Упрощенный алгоритм поиска пути
            return [start, finish]
        return [-1]
    
    elif req_type == "new":
        # Обновление данных поля
        return True
    
    elif req_type == "finish":
        start = kwargs.get('start')
        if start:
            # Простая реализация: возвращаем точку на расстоянии 5 единиц от старта
            return Vector2Int(start.x + 5, start.y + 5)
        return -1
    
    return -1