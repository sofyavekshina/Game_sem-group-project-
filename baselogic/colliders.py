"""Модуль с классами коллайдеров"""

import abc
import copy
from typing import Any, Self
import pyray
from baselogic import math

class Collider(abc.ABC):
    def __init__(self, position: math.Vector2 = math.Vector2(0, 0), z_index: int = 0, object: Any | None = None) -> None:
        self.position: math.Vector2 = copy.copy(position)
        self._z_index: int = z_index
        self.object: Any | None = object
        self.no_copy: list[str] = ["object"]
    
    @abc.abstractmethod
    def get_arguments(self) -> list | tuple:
        """Возвращяет список аргументов подходящий для встроенной в raylib функции проверки коллизии

        :return: Список аргументов для функции
        :rtype: tuple
        """
    
    def __deepcopy__(self, memo: dict) -> Self:
        obj = type(self)()
        for key, val in self.__dict__.items():
            if not key in self.no_copy:
                obj.__dict__[key] = copy.deepcopy(val)
        return obj

    def __getattr__(self, name):
        if name == "z_index":
            return self.__dict__["_z_index"]
        self.__getattribute__(name)

    def __setattr__(self, name, value):
        if name == "z_index":
            if not self.object is None and not self.object.object_list is None:
                self.object.object_list.change_collider_z_index(self.object.object_list_index, value)
            else:
                self._z_index = value
        else:
            self.__dict__[name] = value


class RectCollider(Collider):
    def __init__(self, position: math.Vector2 = math.Vector2(0, 0), size: math.Vector2 = math.Vector2(0, 0), z_index: int = 0, object: Any | None = None):
        super().__init__(position, z_index, object)

        self.size: math.Vector2 = copy.copy(size)
    
    def get_arguments(self):
        return [(self.position.x, self.position.y, self.size.x, self.size.y)]


class CircleCollider(Collider):
    def __init__(self, position: math.Vector2 = math.Vector2(0, 0), radius: int | float = 0, z_index: int = 0, object: Any | None = None):
        super().__init__(position, z_index, object)

        self.radius: float = float(radius)
    
    def get_arguments(self):
        return (self.position.x, self.position.y), self.radius


class LineCollider(Collider):
    def __init__(self, position: math.Vector2 = math.Vector2(0, 0), end_position: math.Vector2 = math.Vector2(0, 0), z_index: int = 0, object: Any | None = None):
        super().__init__(position, z_index, object)

        self.end_position: math.Vector2 = copy.copy(end_position)
    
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

    if collider_1.position.y + collider_1.size.y > collider_2.position.y \
        and collider_2.position.y + collider_2.size.y > collider_1.position.y \
        and collider_1.position.x + collider_1.size.x > collider_2.position.x \
        and collider_2.position.x + collider_2.size.x > collider_1.position.x:
        return True
    return False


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