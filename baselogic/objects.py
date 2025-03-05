"""Модуль с базовыми объектами: GameObject, Image, Camera"""

import abc
import copy
from typing import Self
import typing
import pyray
import raylib
import raylib.colors
from baselogic import colliders, math

class GameObject:
    def __init__(self, position: math.Vector2 = math.Vector2(0, 0), z_index: int = 0, collider: colliders.Collider | None = None, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255)) -> None:
        self.position: math.Vector2 = copy.copy(position)
        self.z_index: int = z_index
        self.collider: colliders.Collider | None = copy.deepcopy(collider) # Тут должен храниться коллайдер с относительными координатами (То есть, если коллайдер находится в той же точке, что и объект, у него должны быть координаты (0, 0))
        self.is_active: bool = is_active
        self.color: tuple[int] = copy.copy(color)
    
    def start(self) -> None:
        """Функция, которая выполняется при загрузке объекта на сцену
        """
    
    def update(self) -> None:
        """Функция, которая выполняется каждый кадр сцены. Описывает поведение объекта
        """
    
    def end(self) -> None:
        """Функция, которая выполняется при отгрузке объекта со сцены
        """
    
    def draw(self) -> None:
        """Функция отрисовки объекта\n
        (Использовать методы pyray.begin_drawing и pyray.end_drawing не нужно)
        """
    
    def on_collision(self, object: Self) -> None:
        """Функция, которая выполняется при коллизии с другим объектом

        :param object: Объект, с которым произошла коллизия
        :type object: Self
        """


class RectObject(GameObject):
    def __init__(self, position: math.Vector2 = math.Vector2(0, 0), size: math.Vector2 = math.Vector2(0, 0), z_index: int = 0, collider: colliders.Collider | None = int(), is_active: bool = True, color: tuple[int] = (255, 255, 255, 255)) -> None:
        super().__init__(position, z_index, collider, is_active, color)

        self.size: math.Vector2 = copy.copy(size)
        
        if type(self.collider) is int:
            self.collider = colliders.RectCollider(size=self.size, z_index=self.z_index)
    
    def draw(self):
        pyray.draw_rectangle(int(self.position.x), int(self.position.y), int(self.size.x), int(self.size.y), self.color)


class CircleObject(GameObject):
    def __init__(self, position: math.Vector2 = math.Vector2(0, 0), radius: int = 0, z_index: int = 0, collider: colliders.Collider | None = int(), is_active: bool = True, color: tuple[int] = (255, 255, 255, 255)) -> None:
        super().__init__(position, z_index, collider, is_active, color)

        self.radius: int = radius
        
        if type(self.collider) is int:
            self.collider = colliders.CircleCollider(radius=self.radius, z_index=self.z_index)
    
    def draw(self):
        pyray.draw_circle(int(self.position.x), int(self.position.y), int(self.radius), self.color)


class ImageObject(GameObject):
    def __init__(self, path: str, position: math.Vector2 = math.Vector2(0, 0), scale: float | int = 1.0, z_index: int = 0, collider: colliders.Collider | None = int(), is_active: bool = True, color: tuple[int] = (255, 255, 255, 255)) -> None:
        super().__init__(position, z_index, collider, is_active, color)

        self.path: str = path
        self.scale: float = float(scale)
    
    def start(self):
        image = pyray.load_image(self.path)
        self.texture: pyray.Texture = pyray.load_texture_from_image(image)
        pyray.unload_image(image)

        if type(self.collider) is int:
            self.collider = colliders.RectCollider(size=math.Vector2(self.texture.width * self.scale, self.texture.height * self.scale), z_index=self.z_index)
    
    def end(self):
        pyray.unload_texture(self.texture)
    
    def draw(self):
        pyray.draw_texture_ex(self.texture, (self.position.x, self.position.y), 0, self.scale, self.color)


def check_collision_objects_force(object_1: GameObject, object_2: GameObject) -> bool:
    """Проверяет коллизию двух объектов не учитывая значение z_index

    :param object_1: Первый объект
    :type object_1: GameObject
    :param object_2: Второй объект
    :type object_2: GameObject
    :return: Возвращает True, если два объекта пересекаются, иначе возвращает False
    :rtype: bool
    """

    if object_1.collider is None or object_2.collider is None:
        return False

    collider_1 = copy.deepcopy(object_1.collider)
    collider_1.position += object_1.position

    collider_2 = copy.deepcopy(object_2.collider)
    collider_2.position += object_2.position

    return colliders.check_collision_force(collider_1, collider_2)


def check_collision_objects(object_1: GameObject, object_2: GameObject) -> bool:
    """Проверяет коллизию двух объектов

    :param object_1: Первый объект
    :type object_1: GameObject
    :param object_2: Второй объект
    :type object_2: GameObject
    :return: Возвращает True, если два объекта пересекаются, иначе возвращает False
    :rtype: bool
    """

    if object_1.collider is None or object_2.collider is None:
        return False
    
    if object_1.collider.z_index != object_2.collider.z_index:
        return False
    
    return check_collision_objects_force(object_1, object_2)