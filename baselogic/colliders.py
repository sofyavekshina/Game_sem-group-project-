"""Модуль с классами коллайдеров"""

import abc
import copy
import pyray

class Collider(abc.ABC):
    def __init__(self, position: type[pyray.Vector2] | list[int | float] | tuple[int | float] = (0, 0), z_index: int = 0) -> None:
        self.position: pyray.Vector2 = pyray.Vector2()
        self.z_index: int = z_index
        
        if type(position) is pyray.Vector2:
            self.position = copy.copy(position)
        else:
            self.position.x = position[0]
            self.position.y = position[1]
    
    @abc.abstractmethod
    def get_arguments(self) -> list | tuple:
        """Возвращяет список аргументов подходящий для встроенной в raylib функции проверки коллизии

        :return: Список аргументов для функции
        :rtype: tuple
        """


class RectCollider(Collider):
    def __init__(self, position: type[pyray.Vector2] | list[int | float] | tuple[int | float] = (0, 0), size: type[pyray.Vector2] | list[int | float] | tuple[int | float] = (0, 0), z_index: int = 0):
        super().__init__(position, z_index)

        self.size: pyray.Vector2 = pyray.Vector2()

        if type(size) is pyray.Vector2:
            self.size = copy.copy(size)
        else:
            self.size.x = size[0]
            self.size.y = size[1]
    
    def get_arguments(self):
        return [(self.position.x, self.position.y, self.size.x, self.size.y)]


class CircleCollider(Collider):
    def __init__(self, position: type[pyray.Vector2] | list[int | float] | tuple[int | float] = (0, 0), radius: int | float = 0, z_index: int = 0):
        super().__init__(position, z_index)

        self.radius: float = float(radius)
    
    def get_arguments(self):
        return (self.position.x, self.position.y), self.radius


class LineCollider(Collider):
    def __init__(self, position: type[pyray.Vector2] | list[int | float] | tuple[int | float] = (0, 0), end_position: type[pyray.Vector2] | list[int | float] | tuple[int | float] = (0, 0), z_index: int = 0):
        super().__init__(position, z_index)

        self.end_position: pyray.Vector2 = pyray.Vector2()

        if type(end_position) is pyray.Vector2:
            self.end_position = copy.copy(end_position)
        else:
            self.end_position.x = end_position[0]
            self.end_position.y = end_position[1]
    
    def get_arguments(self):
        return (self.position.x, self.position.y), (self.end_position.x, self.end_position.y)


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


def check_collision_force(collider_1: Collider | None, collider_2: Collider | None) -> bool:
    """Проверяет коллизию двух коллайдеров не учитывая значение z_index

    :param collider_1: Первый коллайдер
    :type colider_1: Collider
    :param collider_2: Второй коллайдер
    :type collider_2: Collider
    :return: Возвращает True, если два коллайдера пересекаются, иначе возвращает False
    :rtype: bool
    """

    if collider_1 is None or collider_2 is None:
        return False
    
    collision_function = collision_functions.get(type(collider_1), dict()).get(type(collider_2), None)

    if collision_function is None:
        collision_function = collision_functions.get(type(collider_2), dict()).get(type(collider_1), None)

        if collision_function is None:
            raise TypeError(f"Нельзя проверить коллизию меджу {collider_1.__class__.__name__} и {collider_2.__class__.__name__}")
        
        return collision_function(*collider_2.get_arguments(), *collider_1.get_arguments())
    return collision_function(*collider_1.get_arguments(), *collider_2.get_arguments())


def check_collision(collider_1: Collider | None, collider_2: Collider | None) -> bool:
    """Проверяет коллизию двух коллайдеров

    :param collider_1: Первый коллайдер
    :type colider_1: Collider
    :param collider_2: Второй коллайдер
    :type collider_2: Collider
    :return: Возвращает True, если два коллайдера пересекаются, иначе возвращает False
    :rtype: bool
    """

    if collider_1 is None or collider_2 is None:
        return False
    
    if collider_1.z_index != collider_2.z_index:
        return False
    
    return check_collision_force(collider_1, collider_2)