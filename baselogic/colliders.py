"""Модуль с классами коллайдеров"""

import copy
from typing import Any, Self
from baselogic import math


class Collider:
    """Класс коллайдера. Используется для проверки столкновений между объектами
    position - положение коллайдера относительно объекта
    size - размер коллайдера относительно объекта (размер (1, 1) значит, что размеры коллайдера равны размеру объекта)
    z_index - уровень коллайдера (если у коллайдеров разные уровни, между ними не проверяются коллизии)
    gameobject - объект, к которому принадлежит коллайдер
    """

    def __init__(
        self,
        position: math.Vector2 = math.Vector2(0, 0),
        size: math.Vector2 = math.Vector2(0, 0),
        z_index: int = 0,
        gameobject: Any | None = None,
    ):
        self.position: math.Vector2 = copy.copy(position)
        self.size: math.Vector2 = copy.copy(size)
        self._z_index: int = z_index
        self.gameobject: Any | None = gameobject
        self.no_copy: list[str] = ["gameobject"]

    def __deepcopy__(self, memo: dict) -> Self:
        obj = type(self)()
        for key, val in self.__dict__.items():
            if not key in self.no_copy:
                obj.__dict__[key] = copy.deepcopy(val)
        return obj

    def __getattr__(self, name):
        if name == "z_index":
            return self._z_index
        return self.__getattribute__(name)

    def __setattr__(self, name, value):
        if name == "FORCE_z_index":
            self._z_index = value
        elif name == "z_index":
            if not self.gameobject is None and not self.gameobject.object_list is None:
                self.gameobject.object_list.change_collider_z_index(
                    self.gameobject.object_list_index, value
                )
            else:
                self._z_index = value
        else:
            self.__dict__[name] = value


def check_collision_force(
    collider_1: Collider | None, collider_2: Collider | None
) -> bool:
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

    if (
        collider_1.position.y + collider_1.size.y > collider_2.position.y
        and collider_2.position.y + collider_2.size.y > collider_1.position.y
        and collider_1.position.x + collider_1.size.x > collider_2.position.x
        and collider_2.position.x + collider_2.size.x > collider_1.position.x
    ):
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
