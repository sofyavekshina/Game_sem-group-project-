"""Модуль с базовыми объектами: GameObject, Image, Camera"""

import abc
import copy
from typing import Self
import typing
import pyray
import raylib
import raylib.colors
from baselogic.colliders import CircleCollider, Collider, RectCollider, check_collision_force
from baselogic.math import Vector2
from baselogic.render import PyrayRenderCircle, PyrayRenderImage, PyrayRenderRect, Render, RenderCircle, RenderImage, RenderRect

class GameObject:
    def __init__(self, name: str = "object", position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), z_index: int = 0, collider: Collider | None = None, display: type[Render] | None = None, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255), tags: set[str] = set()) -> None:
        self.name: str = name
        self.position: Vector2 = copy.copy(position)
        self.size: Vector2 = copy.copy(size)
        self.z_index: int = z_index
        self.collider: Collider | None = copy.deepcopy(collider) # Тут должен храниться коллайдер с относительными координатами (То есть, если коллайдер находится в той же точке, что и объект, у него должны быть координаты (0, 0))
        self.display: type[Render] | None = display
        self.is_active: bool = is_active
        self.color: tuple[int] = copy.copy(color)
        self.tags: set[str] = copy.copy(tags)
    
    def add_tag(self, tag: str) -> None:
        """Добавляет тег в список тегов

        :param tag: Тег, который надо добавить
        :type tag: str
        """

        self.tags.add(tag)
    
    def remove_tag(self, tag: str) -> None:
        """Удаляет тег из списка тегов

        :param tag: Тег, который нужно удалить
        :type tag: str
        """

        try:
            self.tags.remove(tag)
        except KeyError: pass
    
    def check_tag(self, tag: str) -> bool:
        """Проверяет, есть ли тег в списке тегов

        :param tag: Тег, который нужно проверить
        :type tag: str
        :return: True, если тег есть в списке, иначе False
        :rtype: bool
        """

        return tag in self.tags
    
    def start(self) -> None:
        """Функция, которая выполняется при загрузке объекта на сцену
        """
    
    def update(self) -> None:
        """Функция, которая выполняется каждый кадр сцены. Описывает поведение объекта
        """
    
    def end(self) -> None:
        """Функция, которая выполняется при отгрузке объекта со сцены
        """
    
    def on_collision(self, object: Self) -> None:
        """Функция, которая выполняется при коллизии с другим объектом

        :param object: Объект, с которым произошла коллизия
        :type object: Self
        """


class RectObject(GameObject):
    def __init__(self, name: str = "rectangle", position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), z_index: int = 0, collider: Collider | None = int(), display: type[RenderRect] | None = PyrayRenderRect, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255), tags: set[str] = set()) -> None:
        super().__init__(name, position, size, z_index, collider, is_active, color, tags)
        
        if type(self.collider) is int:
            self.collider = RectCollider(size=self.size, z_index=self.z_index)


class CircleObject(GameObject):
    def __init__(self, name: str = "circle", position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), radius: int = 0, z_index: int = 0, collider: Collider | None = int(), display: type[RenderCircle] | None = PyrayRenderCircle, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255), tags: set[str] = set()) -> None:
        super().__init__(name, position, size, z_index, collider, is_active, color, tags)

        self.radius: int = radius
        
        if type(self.collider) is int:
            self.collider = CircleCollider(radius=self.radius, z_index=self.z_index)


class ImageObject(GameObject):
    def __init__(self, path: str, name: str = "image", position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), scale: float | int = 1.0, z_index: int = 0, collider: Collider | None = int(), display: type[RenderImage] | None = PyrayRenderImage, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255), tags: set[str] = set()) -> None:
        super().__init__(name, position, size, z_index, collider, is_active, color, tags)

        self.path: str = path
        self.scale: float = float(scale)
    
    def start(self):
        image = pyray.load_image(self.path)
        self.texture: pyray.Texture = pyray.load_texture_from_image(image)
        pyray.unload_image(image)

        if type(self.collider) is int:
            self.collider = RectCollider(size=Vector2(self.texture.width * self.scale, self.texture.height * self.scale), z_index=self.z_index)
    
    def end(self):
        pyray.unload_texture(self.texture)


class Camera:
    def __init__(self, position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), screen_position: Vector2 = Vector2(0, 0), screen_size: Vector2 = Vector2(0, 0), is_active: bool = True) -> None:
        self.position: Vector2 = position
        self.size: Vector2 = size
        self.screen_position: Vector2 = screen_position
        self.screen_size: Vector2 = screen_size
        self.is_active: bool = is_active
    
    def check_object(self, object: GameObject) -> bool:
        """Проверяет, попадает ли объект в поле зрения камеры

        :param object: Объект, который нужно проверить
        :type object: GameObject
        :return: True, если объект попадает в поле зрения, иначе False
        :rtype: bool
        """

        obj_x1 = object.position.x
        obj_x2 = object.position.x + object.size.x
        obj_y1 = object.position.y
        obj_y2 = object.position.y + object.size.y

        camera_x1 = self.position.x
        camera_x2 = self.position.x + self.size.x
        camera_y1 = self.position.y
        camera_y2 = self.position.y + self.size.y

        if obj_x2 > camera_x1 and obj_x1 < camera_x2 and obj_y2 > camera_y1 and obj_y1 < camera_y2:
            return True
        return False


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

    return check_collision_force(collider_1, collider_2)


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