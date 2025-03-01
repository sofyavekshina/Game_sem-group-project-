"""Модуль с классами коллайдеров"""

import abc
import pyray

class Collider(abc.ABC):
    def __init__(self, position: type[pyray.Vector2] | list[int] | tuple[int] = (0, 0), z_index: int = 0) -> None:
        self.x: int
        self.y: int
        self.z_index: int = z_index
        
        if type(position) is pyray.Vector2:
            self.x = int(position.x)
            self.y = int(position.y)
        else:
            self.x = position[0]
            self.y = position[1]
    
    @abc.abstractmethod
    def get_arguments(self) -> list | tuple:
        """Возвращяет список аргументов подходящий для встроенной в raylib функции проверки коллизии

        :return: Список аргументов для функции
        :rtype: tuple
        """

class RectCollider(Collider):
    def __init__(self, position = (0, 0), z_index = 0, size: type[pyray.Vector2] | list[int] | tuple[int] = (0, 0)):
        super().__init__(position, z_index)

        self.width: int
        self.height: int

        if type(size) is pyray.Vector2:
            self.width = int(size.x)
            self.height = int(size.y)
        else:
            self.width = size[0]
            self.height = size[1]
    
    def get_arguments(self):
        return [(self.x, self.y, self.width, self.height)]

class CircleCollider(Collider):
    def __init__(self, position = (0, 0), z_index = 0, radius: int = 0):
        super().__init__(position, z_index)

        self.radius: int = radius
    
    def get_arguments(self):
        return (self.x, self.y), self.radius

class LineCollider(Collider):
    def __init__(self, position = (0, 0), z_index = 0, end_position: type[pyray.Vector2] | list[int] | tuple[int] = (0, 0)):
        super().__init__(position, z_index)

        self.end_x: int
        self.end_y: int

        if type(end_position) is pyray.Vector2:
            self.end_x = int(end_position.x)
            self.end_y = int(end_position.y)
        else:
            self.end_x = end_position[0]
            self.end_y = end_position[1]
    
    def get_arguments(self):
        return (self.x, self.y), (self.end_x, self.end_y)

collision_functions = {
    RectCollider: {
        RectCollider: pyray.check_collision_recs,
    },
    CircleCollider: {
        RectCollider: pyray.check_collision_circle_rec,
        CircleCollider: pyray.check_collision_circles,
        LineCollider: pyray.check_collision_circle_line,
    },
    LineCollider: {
        LineCollider: pyray.check_collision_lines,
    }
}

def check_collision_force(collider_1: Collider, collider_2: Collider) -> bool:
    """Проверяет коллизию двух коллайдеров не учитывая значение z_index

    :param collider_1: Первый коллайдер
    :type colider_1: Collider
    :param collider_2: Второй коллайдер
    :type collider_2: Collider
    :return: Возвращает True, если два коллайдера пересекаются, иначе возвращает False
    :rtype: bool
    """
    
    collision_function = collision_functions.get(type(collider_1), dict()).get(type(collider_2), None)

    if collision_function is None:
        collision_function = collision_functions.get(type(collider_2), dict()).get(type(collider_1), None)

        if collision_function is None:
            raise TypeError(f"Нельзя проверить коллизию меджу {collider_1.__class__.__name__} и {collider_2.__class__.__name__}")
        
        return collision_function(*collider_2.get_arguments(), *collider_1.get_arguments())
    return collision_function(*collider_1.get_arguments(), *collider_2.get_arguments())

def check_collision(collider_1: Collider, collider_2: Collider) -> bool:
    """Проверяет коллизию двух коллайдеров

    :param collider_1: Первый коллайдер
    :type colider_1: Collider
    :param collider_2: Второй коллайдер
    :type collider_2: Collider
    :return: Возвращает True, если два коллайдера пересекаются, иначе возвращает False
    :rtype: bool
    """

    if collider_1.z_index != collider_2.z_index:
        return False
    
    return check_collision_force(collider_1, collider_2)