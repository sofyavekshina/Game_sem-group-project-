"""Модуль с классами коллайдеров"""

import copy
from typing import Any, Self
from baselogic.math import Vector2


class Collider:
    """Класс коллайдера. Используется для проверки столкновений между объектами
    position - положение коллайдера относительно объекта
    size - размер коллайдера относительно объекта (размер (1, 1) значит, что размеры коллайдера равны размеру объекта)
    z_index - уровень коллайдера (если у коллайдеров разные уровни, между ними не проверяются коллизии)
    gameobject - объект, к которому принадлежит коллайдер
    """

    def __init__(
        self,
        position: Vector2 = Vector2(0, 0),
        size: Vector2 = Vector2(1, 1),
        z_index: int = 0,
        gameobject: Any | None = None,
    ):
        self._position: Vector2 = copy.copy(position)
        self._size: Vector2 = copy.copy(size)
        self._absolute_position: Vector2 = Vector2()
        self._absolute_size: Vector2 = Vector2()
        self._z_index: int = z_index
        self.gameobject: Any | None = gameobject
        self.no_copy: list[str] = ["gameobject"]

    def __deepcopy__(self, memo: dict) -> Self:
        obj = type(self)()
        for key, val in self.__dict__.items():
            if not key in self.no_copy:
                obj.__dict__[key] = copy.deepcopy(val)
        return obj

    def update_position(self) -> None:
        if not self.gameobject is None:
            self._position = self._absolute_position - self.gameobject.position

    def update_size(self) -> None:
        if not self.gameobject is None:
            self._size = self._absolute_size / self.gameobject.size

    def update_absolute_position(self) -> None:
        if not self.gameobject is None:
            self._absolute_position = self._position + self.gameobject.position

    def update_absolute_size(self) -> None:
        if not self.gameobject is None:
            self._absolute_size = self._size * self.gameobject.size

    @property
    def position(self) -> Vector2:
        """Относительная позиция коллайдера"""
        return self._position

    @position.setter
    def position(self, val: Vector2) -> None:
        self._position = val
        self.update_absolute_position()

    @property
    def size(self) -> Vector2:
        """Относительный размер коллайдера"""
        return self._size

    @size.setter
    def size(self, val: Vector2) -> None:
        self._size = val
        self.update_absolute_size()

    @property
    def absolute_position(self) -> Vector2:
        """Абсолютная позиция коллайдера"""
        return self._absolute_position

    @absolute_position.setter
    def absolute_position(self, val: Vector2) -> None:
        self._absolute_position = val
        self.update_position()

    @property
    def absolute_size(self) -> Vector2:
        """Абсолютный размер коллайдера"""
        return self._absolute_size

    @absolute_size.setter
    def absolute_size(self, val: Vector2) -> None:
        self._absolute_size = val
        self.update_size()

    @property
    def z_index(self) -> int:
        """Уровень коллайдера"""
        return self._z_index

    @z_index.setter
    def z_index(self, val: int) -> None:
        if not self.gameobject is None and not self.gameobject.object_list is None:
            self.gameobject.object_list.change_collider_z_index(
                self.gameobject.object_list_index, val
            )
        else:
            self._z_index = val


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
    #print(f"{collider_1.absolute_position.y + collider_1.absolute_size.y} > {collider_2.absolute_position.y}")
    #print(f"{collider_2.absolute_position.y + collider_2.absolute_size.y} > {collider_1.absolute_position.y}")
    if (
        collider_1.absolute_position.y + collider_1.absolute_size.y
        > collider_2.absolute_position.y
        and collider_2.absolute_position.y + collider_2.absolute_size.y
        > collider_1.absolute_position.y
        and collider_1.absolute_position.x + collider_1.absolute_size.x
        > collider_2.absolute_position.x
        and collider_2.absolute_position.x + collider_2.absolute_size.x
        > collider_1.absolute_position.x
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


