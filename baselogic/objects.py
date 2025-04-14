"""Модуль с базовыми объектами: GameObject, Image, Camera"""

import copy
from typing import Any, Self
import pyray
from baselogic.colliders import CircleCollider, Collider, RectCollider, check_collision_force
from baselogic.math import Vector2
from baselogic.render import PyrayRenderCircle, PyrayRenderImage, PyrayRenderImagePro, PyrayRenderRect, PyrayRenderText, Render, RenderCircle, RenderImage, RenderImagePro, RenderRect, RenderText
class GameObject:
    id_counter: int = 0

    def __init__(self, name: str = "object", position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), z_index: int = 0, collider: Collider | None = None, display: type[Render] | None = None, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255), tags: set[str] = set()) -> None:
        self.name: str = name
        self.position: Vector2 = copy.copy(position)
        self.size: Vector2 = copy.copy(size)
        self._z_index: int = z_index
        self.collider: Collider | None = copy.deepcopy(collider) # Тут должен храниться коллайдер с относительными координатами (То есть, если коллайдер находится в той же точке, что и объект, у него должны быть координаты (0, 0))
        self._absolute_collider: Collider | None = copy.deepcopy(collider)
        self.display: type[Render] | None = display
        self.is_active: bool = is_active
        self.color: tuple[int] = copy.copy(color)
        self.tags: set[str] = copy.copy(tags)
        self.collizions: set[int] = set()
        self.awakened: bool = False
        self.object_list: Any | None = None
        self.object_list_index: int | None = None
        self.no_copy: list[str] = ["object_list", "object_list_index"]
        self.id: int = GameObject.id_counter
        GameObject.id_counter += 1

        if not self.collider is None:
            self.collider.object = self
    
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
    
    def awake(self) -> None:
        """Функция, которая выполняется при первой загрузке объекта на сцену
        """
    
    def start(self) -> None:
        """Функция, которая выполняется при загрузке объекта на сцену
        """
    
    def update(self) -> None:
        """Функция, которая выполняется каждый кадр сцены. Описывает поведение объекта
        """
    
    def end(self) -> None:
        """Функция, которая выполняется при отгрузке объекта со сцены
        """
    
    def on_collision_enter(self, object: Self) -> None:
        """Функция, которая выполняется один раз при коллизии с другим объектом

        :param object: Объект, с которым произошла коллизия
        :type object: Self
        """

    def on_collision_stay(self, object: Self) -> None:
        """Функция, которая выполняется при постоянной коллизии с другим объектом

        :param object: Объект, с которым произошла коллизия
        :type object: Self
        """

    def on_collision_exit(self, object: Self) -> None:
        """Функция, которая выполняется один раз при выходе из коллизии с другим объектом

        :param object: Объект, который вышел из коллизии
        :type object: Self
        """
    
    def on_hover(self, cursor_position: Vector2) -> None:
        """Функция, которая выполняется при наведении курсора на объект

        :param cursor_position: Текущая позиция курсора
        :type cursor_position: Vector2
        """
    
    def in_bound(self, point: Vector2) -> bool:
        x1 = self.position.x
        x2 = self.position.x + self.size.x
        y1 = self.position.y
        y2 = self.position.y + self.size.y

        return point.x > x1 and point.x < x2 and point.y > y1 and point.y < y2
    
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
            if not self.object_list is None:
                self.object_list.change_z_index(self.object_list_index, value)
            else:
                self._z_index = value
        else:
            self.__dict__[name] = value


class RectObject(GameObject):
    def __init__(self, name: str = "rectangle", position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), z_index: int = 0, collider: RectCollider | None = RectCollider(Vector2(0, 0), Vector2(1, 1)), display: type[RenderRect] | None = PyrayRenderRect, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255), tags: set[str] = set()) -> None:
        super().__init__(name, position, size, z_index, collider, display, is_active, color, tags)

        self.collider: RectCollider | None
        self.display: type[RenderRect] | None
    
    def update(self):
        if not self.collider is None:
            self._absolute_collider.position = self.position + self.collider.position
            self._absolute_collider.size = Vector2(self.size.x * self.collider.size.x, self.size.y * self.collider.size.y)

class CircleObject(GameObject):
    def __init__(self, name: str = "circle", position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), radius: int = 0, z_index: int = 0, collider: CircleCollider | None = CircleCollider(Vector2(0, 0), 1), display: type[RenderCircle] | None = PyrayRenderCircle, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255), tags: set[str] = set()) -> None:
        super().__init__(name, position, size, z_index, collider, display, is_active, color, tags)

        self.radius: int = radius
        self.collider: CircleCollider | None
        self.display: type[RenderCircle] | None
        self._absolute_collider: CircleCollider | None
    
    def update(self):
        if not self.collider is None:
            self._absolute_collider.position = self.position + self.collider.position
            self._absolute_collider.radius = self.radius * self.collider.radius


imageobject_textures: dict[str, dict[int, pyray.Texture]] = {}

class ImageObject(GameObject):
    def __init__(self, path: str = "", name: str = "image", position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), scale: float | int = 1.0, z_index: int = 0, collider: RectCollider | None = RectCollider(Vector2(0, 0), Vector2(1, 1)), display: type[RenderImage] | None = PyrayRenderImage, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255), tags: set[str] = set()) -> None:
        super().__init__(name, position, size, z_index, collider, display, is_active, color, tags)

        self.path: str = path
        self.scale: float = float(scale)
        self.collider: RectCollider | None
        self.display: type[RenderImage] | None
        self._absolute_collider: RectCollider | None
    
    def start(self):
        if imageobject_textures.get(self.path) is None:
            image = pyray.load_image(self.path)
            texture = pyray.load_texture_from_image(image)
            pyray.unload_image(image)
            imageobject_textures[self.path] = texture
    
    def update(self):
        if not self.collider is None:
            self._absolute_collider.position = self.position + self.collider.position
            self._absolute_collider.size = Vector2(self.size.x * self.collider.size.x, self.size.y * self.collider.size.y)
        self.size.x = imageobject_textures[self.path].width * self.scale
        self.size.y = imageobject_textures[self.path].height * self.scale
    
    def end(self):
        pyray.unload_texture(imageobject_textures[self.path])
        imageobject_textures.pop(self.path)


class ProImageObject(GameObject):
    def __init__(self, path: str = "", name: str = "pro image", position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), origin_position: Vector2 = Vector2(0, 0), origin_size: Vector2 = Vector2(0, 0), rotation: float = 0, z_index: int = 0, collider: RectCollider | None = RectCollider(Vector2(0, 0), Vector2(1, 1)), display: type[RenderImagePro] | None = PyrayRenderImagePro, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255), tags: set[str] = set()) -> None:
        super().__init__(name, position, size, z_index, collider, display, is_active, color, tags)

        self.path: str = path
        self.origin_position = copy.copy(origin_position)
        self.origin_size = copy.copy(origin_size)
        self.rotation = float(rotation)
        self.collider: RectCollider | None
        self.display: type[RenderImagePro] | None
        self._absolute_collider: RectCollider | None
    
    def start(self):
        if imageobject_textures.get(self.path) is None:
            image = pyray.load_image(self.path)
            texture = pyray.load_texture_from_image(image)
            pyray.unload_image(image)
            imageobject_textures[self.path] = texture
    
    def update(self):
        if not self.collider is None:
            self._absolute_collider.position = self.position + self.collider.position
            self._absolute_collider.size = Vector2(self.size.x * self.collider.size.x, self.size.y * self.collider.size.y)
    
    def end(self):
        pyray.unload_texture(imageobject_textures[self.path])
        imageobject_textures.pop(self.path)


textobject_fonts: dict[str, pyray.Font] = {}

class TextObject(GameObject):
    def __init__(self, font_path: str = "", name: str = "text", text: str = "Text", font_size: int = 11, spacing: int = 0, position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), z_index: int = 0, collider: Collider | None = None, display: type[RenderText] | None = PyrayRenderText, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255), tags: set[str] = set()) -> None:
        super().__init__(name, position, size, z_index, collider, display, is_active, color, tags)

        self.path: str = font_path
        self.text: str = text
        self.font_size: int = int(font_size)
        self.spacing: int = int(spacing)
        self.collider: Collider | None
        self.display: type[RenderText] | None
        self._absolute_collider: Collider | None
    
    def load_font(self, font_size: int) -> None:
        font_size = int(font_size)
        if textobject_fonts.get(self.path, None) is None:
            textobject_fonts[self.path] = {}
        if textobject_fonts[self.path].get(font_size, None) is None:
            font = pyray.load_font_ex(self.path, int(font_size), None, 0)
            textobject_fonts[self.path][font_size] = font
    
    def change_font_size(self, font_size: int) -> None:
        self.font_size = int(font_size)
        self.load_font(self.font_size)
    
    def start(self):
        self.load_font(self.font_size)
    
    def update(self):
        if not self.collider is None:
            self._absolute_collider.position = self.position + self.collider.position
    
    def end(self):
        for size, font in textobject_fonts[self.path].items():
            pyray.unload_font(font)
        textobject_fonts.pop(self.path)

class Camera:
    def __init__(self, position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), scale: float | int = 1, is_active: bool = True) -> None:
        self.position: Vector2 = copy.copy(position)
        self.size: Vector2 = copy.copy(size)
        self.scale: float = float(scale)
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
        camera_x2 = self.position.x + self.size.x / self.scale
        camera_y1 = self.position.y
        camera_y2 = self.position.y + self.size.y / self.scale

        if obj_x2 > camera_x1 and obj_x1 < camera_x2 and obj_y2 > camera_y1 and obj_y1 < camera_y2:
            return True
        return False
    
    def world_to_screen_point(self, point: Vector2) -> Vector2:
        """Перобразует позицию объекта в позицию на экране

        :param point: Позиция объекта
        :type point: Vector2
        :return: Позиция на экране
        :rtype: Vector2
        """

        point = copy.copy(point)

        point.x -= self.position.x
        point.y -= self.position.y

        point.x *= self.scale
        point.y *= self.scale

        return point
    
    def screen_to_world_point(self, point: Vector2) -> Vector2:
        """Перобразует позицию на экране в позицию объекта

        :param point: Позиция на экране
        :type point: Vector2
        :return: Позиция объекта
        :rtype: Vector2
        """

        point = copy.copy(point)

        point.x /= self.scale
        point.y /= self.scale

        point.x += self.position.x
        point.y += self.position.y

        return point
    
    def world_to_screen_size(self, size: Vector2) -> Vector2:
        """Перобразует размер объекта в размер на экране

        :param size: Размер объекта
        :type size: Vector2
        :return: Размер на экране
        :rtype: Vector2
        """

        size = copy.copy(size)

        size.x *= self.scale
        size.y *= self.scale

        return size
    
    def screen_to_world_size(self, size: Vector2) -> Vector2:
        """Перобразует размер на экране в размер объекта

        :param size: Размер на экране
        :type size: Vector2
        :return: Размер объекта
        :rtype: Vector2
        """

        size = copy.copy(size)

        size.x /= self.scale
        size.y /= self.scale

        return size
    
    def draw_gameobject_rect(self, object: RectObject) -> None:
        """Отображает прямоугольник на экране

        :param object: Объект, который надо отобразить
        :type object: RectObject
        """

        position = self.world_to_screen_point(object.position)
        size = self.world_to_screen_size(object.size)

        object.display.render(position.x, position.y, size.x, size.y, object.color)
    
    def draw_gameobject_circle(self, object: CircleObject) -> None:
        """Отображает круг на экране

        :param object: Объект, который надо отобразить
        :type object: CircleObject
        """

        position = self.world_to_screen_point(object.position)
        radius = object.radius * self.scale

        object.display.render(position.x, position.y, radius, object.color)
    
    def draw_gameobject_image(self, object: ImageObject) -> None:
        """Отображает изображение на экране

        :param object: Объект, который надо отобразить
        :type object: ImageObject
        """

        position = self.world_to_screen_point(object.position)
        scale = object.scale * self.scale

        object.display.render(position.x, position.y, scale, imageobject_textures[object.path], object.color)
    
    def draw_gameobject_image_pro(self, object: ProImageObject) -> None:
        """Отображает изображение с расширенными параметрами на экране

        :param object: Объект, который надо отобразить
        :type object: ProImageObject
        """

        position = self.world_to_screen_point(object.position)
        size = self.world_to_screen_size(object.size)

        object.display.render(position, size, object.origin_position, object.origin_size, object.rotation, imageobject_textures[object.path], object.color)
    
    def draw_gameobject_text(self, object: TextObject) -> None:
        """Отображает текст на экране

        :param object: Объект, который надо отобразить
        :type object: TextObject
        """

        position = self.world_to_screen_point(object.position)
        font_size = object.font_size * self.scale
        spacing = object.spacing * self.scale
        
        object.load_font(font_size)

        object.display.render(position.x, position.y, object.text, textobject_fonts[object.path][int(font_size)], font_size, spacing, object.color)
    
    def draw_gameobject(self, object: GameObject) -> None:
        """Отображает объект на экране

        :param object: Объект
        :type object: GameObject
        """

        if object.display is None:
            return

        draw = {
            RenderRect: self.draw_gameobject_rect,
            RenderCircle: self.draw_gameobject_circle,
            RenderImage: self.draw_gameobject_image,
            RenderImagePro: self.draw_gameobject_image_pro,
            RenderText: self.draw_gameobject_text,
        }

        draw[object.display.__base__](object)
    
    def draw_uiobject_rect(self, uiobject: RectObject) -> None:
        """Отображает прямоугольник на экране

        :param uiobject: Объект, который надо отобразить
        :type uiobject: RectObject
        """

        uiobject.display.render(uiobject.position.x, uiobject.position.y, uiobject.size.x, uiobject.size.y, uiobject.color)
    
    def draw_uiobject_circle(self, uiobject: CircleObject) -> None:
        """Отображает круг на экране

        :param uiobject: Объект, который надо отобразить
        :type uiobject: CircleObject
        """

        uiobject.display.render(uiobject.position.x, uiobject.position.y, uiobject.radius, uiobject.color)
    
    def draw_uiobject_image(self, uiobject: ImageObject) -> None:
        """Отображает изображение на экране

        :param uiobject: Объект, который надо отобразить
        :type uiobject: ImageObject
        """

        uiobject.display.render(uiobject.position.x, uiobject.position.y, uiobject.scale, imageobject_textures[uiobject.path], uiobject.color)
    
    def draw_uiobject_image_pro(self, uiobject: ProImageObject) -> None:
        """Отображает изображение с расширенными параметрами на экране

        :param uiobject: Объект, который надо отобразить
        :type uiobject: ProImageObject
        """

        uiobject.display.render(uiobject.position, uiobject.size, uiobject.origin_position, uiobject.origin_size, uiobject.rotation, imageobject_textures[uiobject.path], uiobject.color)
    
    def draw_uiobject_text(self, uiobject: TextObject) -> None:
        """Отображает текст на экране

        :param uiobject: Объект, который надо отобразить
        :type uiobject: TextObject
        """

        uiobject.display.render(uiobject.position.x, uiobject.position.y, uiobject.text, textobject_fonts[uiobject.path][uiobject.font_size], uiobject.font_size, uiobject.spacing, uiobject.color)
    
    def draw_uiobject(self, uiobject: GameObject) -> None:
        """Отображает объект на экране

        :param uiobject: Объект
        :type uiobject: GameObject
        """

        if uiobject.display is None:
            return

        draw = {
            RenderRect: self.draw_uiobject_rect,
            RenderCircle: self.draw_uiobject_circle,
            RenderImage: self.draw_uiobject_image,
            RenderImagePro: self.draw_uiobject_image_pro,
            RenderText: self.draw_uiobject_text,
        }

        draw[uiobject.display.__base__](uiobject)
