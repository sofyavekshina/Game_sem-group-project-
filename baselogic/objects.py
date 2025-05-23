"""Модуль с базовыми объектами: GameObject, Image, Camera"""

import copy
from typing import Any, Self

import pyray
from managers.fonts import FontManager
from managers.textures import TextureManager
from baselogic.colliders import Collider
from baselogic.math import Vector2
from baselogic.render import (
    PyrayRenderImage,
    PyrayRenderImagePro,
    PyrayRenderRect,
    PyrayRenderText,
    Render,
    RenderImage,
    RenderImagePro,
    RenderRect,
    RenderText,
)


class GameObject:
    """Класс игрового объекта и объекта интерфейса
    name - имя объекта
    position - местоположение объекта
    size - размер объекта
    z_index - порядок отображения объекта (Объект с бóльшим z_index будет
    отображаться поверх объекта с меньшим z_index)
    collider - коллайдер объекта
    display - класс отображения объекта
    is_active - активен ли объект. Если он неактивен, он не будет обновляться и отображаться
    color - цвет отображения объекта
    tags - теги объекта. По ним можно будет находить объекты, определять тип и состояние объекта
    """

    id_counter: int = 0

    def __init__(
        self,
        name: str = "object",
        position: Vector2 = Vector2(0, 0),
        size: Vector2 = Vector2(0, 0),
        z_index: int = 0,
        collider: Collider | None = None,
        display: type[Render] | None = None,
        is_active: bool = True,
        color: list[int] = None,
        tags: set[str] | None = None,
    ) -> None:
        self.name: str = name
        self._position: Vector2 = copy.copy(position)
        self._size: Vector2 = copy.copy(size)
        self._z_index: int = z_index
        self.collider: Collider | None = copy.deepcopy(
            collider
        )  # Тут должен храниться коллайдер с относительными координатами.
        # То есть, если коллайдер находится в той же точке, что и объект,
        # у него должны быть координаты (0, 0). А если размер у коллайдера
        # такой же, как и у объекта, то у него должен быть размер (1, 1)
        self.display: type[Render] | None = display
        self.is_active: bool = is_active
        self.color: list[int] = (
            [255, 255, 255, 255] if color is None else copy.copy(color)
        )
        self.tags: set[str] = set() if tags is None else copy.copy(tags)
        self.collizions: set[int] = set()
        self.awakened: bool = False
        self.hovered: bool = False
        self.object_list: Any | None = None
        self.object_list_index: int | None = None
        self.no_copy: list[str] = ["object_list", "object_list_index", "id"]
        self.__id: int = GameObject.id_counter
        GameObject.id_counter += 1

        if not self.collider is None:
            self.collider.gameobject = self
            self.collider.update_absolute_position()
            self.collider.update_absolute_size()

    def add_tag(self, *tags: str) -> None:
        """Добавляет теги в список тегов

        :param tags: Теги, которые надо добавить
        :type tags: str
        """

        for tag in tags:
            self.tags.add(tag)

    def remove_tag(self, *tags: str) -> None:
        """Удаляет теги из списка тегов

        :param tags: Теги, которые нужно удалить
        :type tags: str
        """

        for tag in tags:
            try:
                self.tags.remove(tag)
            except KeyError:
                pass

    def check_tag(self, *tags: str) -> bool:
        """Проверяет, есть ли теги в списке тегов

        :param tags: Теги, которые нужно проверить
        :type tags: str
        :return: True, если все теги есть в списке, иначе False
        :rtype: bool
        """

        for tag in tags:
            if not tag in self.tags:
                return False
        return True

    def awake(self) -> None:
        """Функция, которая выполняется при первой загрузке объекта на сцену"""

    def start(self) -> None:
        """Функция, которая выполняется при загрузке объекта на сцену"""

    def update(self) -> None:
        """Функция, которая выполняется каждый кадр сцены. Описывает поведение объекта"""

    def end(self) -> None:
        """Функция, которая выполняется при отгрузке объекта со сцены"""

    def on_collision_enter(self, gameobject: Self) -> None:
        """Функция, которая выполняется один раз при коллизии с другим объектом

        :param object: Объект, с которым произошла коллизия
        :type object: Self
        """

    def on_collision_stay(self, gameobject: Self) -> None:
        """Функция, которая выполняется при постоянной коллизии с другим объектом

        :param object: Объект, с которым произошла коллизия
        :type object: Self
        """

    def on_collision_exit(self, gameobject: Self) -> None:
        """Функция, которая выполняется один раз при выходе из коллизии с другим объектом

        :param object: Объект, который вышел из коллизии
        :type object: Self
        """

    def on_hover_enter(self, cursor_position: Vector2) -> None:
        """Функция, которая выполняется один раз при наведении курсора на объект

        :param cursor_position: Текущая позиция курсора
        :type cursor_position: Vector2
        """

    def on_hover_stay(self, cursor_position: Vector2) -> None:
        """Функция, которая выполняется при наведении курсора на объект

        :param cursor_position: Текущая позиция курсора
        :type cursor_position: Vector2
        """

    def on_hover_exit(self, cursor_position: Vector2) -> None:
        """Функция, которая выполняется один раз, когда курсор уходит с объекта

        :param cursor_position: Текущая позиция курсора
        :type cursor_position: Vector2
        """

    def in_bound(self, point: Vector2) -> bool:
        """Проверяет, находится ли точка внутри объекта

        :param point: Точка
        :type point: Vector2
        :return: True, если находится, иначе False
        :rtype: bool
        """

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
                if key == "collider" and not obj.__dict__[key] is None:
                    obj.__dict__[key].gameobject = obj
        return obj

    @property
    def position(self) -> Vector2:
        """Позиция объекта"""
        return self._position

    @position.setter
    def position(self, val: Vector2) -> None:
        self._position = val
        if not self.collider is None:
            self.collider.update_absolute_position()

    @property
    def size(self) -> Vector2:
        """Размер объекта"""
        return self._size

    @size.setter
    def size(self, val: Vector2) -> None:
        self._size = val
        if not self.collider is None:
            self.collider.update_absolute_size()

    @property
    def z_index(self) -> float:
        """Порядок наложения объекта"""
        return self._z_index

    @z_index.setter
    def z_index(self, val: float) -> None:
        if not self.object_list is None:
            self.object_list.change_z_index(self.object_list_index, val)
        else:
            self._z_index = val

    @property
    def id(self) -> float:
        """id объекта"""
        return self.__id


class RectObject(GameObject):
    """Класс объекта прямоугольника
    name - имя объекта
    position - местоположение объекта
    size - размер объекта
    z_index - порядок отображения объекта (Объект с бóльшим z_index, будет
    отображаться поверх объекта с меньшим z_index)
    collider - коллайдер объекта
    display - класс отображения объекта
    is_active - активен ли объект. Если он неактивен, он не будет обновляться и отображаться
    color - цвет отображения объекта
    tags - теги объекта. По ним можно будет находить объекта, определять тип и состояние объекта
    """

    def __init__(
        self,
        name: str = "rectangle",
        position: Vector2 = Vector2(0, 0),
        size: Vector2 = Vector2(0, 0),
        z_index: int = 0,
        collider: Collider | None = Collider(Vector2(0, 0), Vector2(1, 1)),
        display: type[RenderRect] | None = PyrayRenderRect,
        is_active: bool = True,
        color: list[int] = None,
        tags: set[str] = None,
    ) -> None:
        super().__init__(
            name, position, size, z_index, collider, display, is_active, color, tags
        )

        self.display: type[RenderRect] | None


imageobject_textures = TextureManager()


class ImageObject(GameObject):
    """Класс объекта изображения
    path - путь к файлу, в котором храниться отображение
    name - имя объекта
    position - местоположение объекта
    size - размер объекта
    scale - масштаб изображения, относительно исходного отображения
    z_index - порядок отображения объекта (Объект с бóльшим z_index, будет
    отображаться поверх объекта с меньшим z_index)
    collider - коллайдер объекта
    display - класс отображения объекта
    is_active - активен ли объект. Если он неактивен, он не будет обновляться и отображаться
    color - цвет отображения объекта
    tags - теги объекта. По ним можно будет находить объекта, определять тип и состояние объекта
    """

    def __init__(
        self,
        path: str = "",
        name: str = "image",
        position: Vector2 = Vector2(0, 0),
        scale: float | int = 1.0,
        z_index: int = 0,
        collider: Collider | None = Collider(Vector2(0, 0), Vector2(1, 1)),
        display: type[RenderImage] | None = PyrayRenderImage,
        is_active: bool = True,
        color: list[int] = None,
        tags: set[str] = None,
    ) -> None:
        super().__init__(
            name,
            position,
            Vector2(),
            z_index,
            collider,
            display,
            is_active,
            color,
            tags,
        )

        self.path: str = path
        self._scale: float = float(scale)
        self.display: type[RenderImage] | None

    def update_size(self) -> None:
        """Обновляет поле size в зависимости от размера изображения и его масштаба"""
        self.size = Vector2(
            imageobject_textures[self.path].width * self._scale,
            imageobject_textures[self.path].height * self._scale,
        )

    def start(self):
        imageobject_textures.load(self.path)
        self.update_size()

    def end(self) -> None:
        """Функция, которая выполняется при отгрузке объекта со сцены"""
        super().end()

    @property
    def scale(self) -> float:
        """Мастштаб изображения"""
        return self._scale

    @scale.setter
    def scale(self, val: float) -> None:
        self._scale = val
        self.update_size()


class ProImageObject(GameObject):
    """Класс объекта изображения с расширенными параметрами отображения
    path - путь к файлу, в котором храниться отображение
    name - имя объекта
    position - местоположение объекта
    size - размер объекта
    origin_position - позиция части исходного изображения, которая будет натягиваться на объект
    origin_size - размер части исходного изображения, которая будет натягиваться на объект
    rotation - поворот изображения в градусах
    z_index - порядок отображения объекта (Объект с бóльшим z_index, будет
    отображаться поверх объекта с меньшим z_index)
    collider - коллайдер объекта
    display - класс отображения объекта
    is_active - активен ли объект. Если он неактивен, он не будет обновляться и отображаться
    color - цвет отображения объекта
    tags - теги объекта. По ним можно будет находить объекта, определять тип и состояние объекта
    """

    def __init__(
        self,
        path: str = "",
        name: str = "pro image",
        position: Vector2 = Vector2(0, 0),
        size: Vector2 = Vector2(0, 0),
        origin_position: Vector2 = Vector2(0, 0),
        origin_size: Vector2 = Vector2(0, 0),
        rotation: float = 0,
        z_index: int = 0,
        collider: Collider | None = Collider(Vector2(0, 0), Vector2(1, 1)),
        display: type[RenderImagePro] | None = PyrayRenderImagePro,
        is_active: bool = True,
        color: list[int] = None,
        tags: set[str] = None,
    ) -> None:
        super().__init__(
            name, position, size, z_index, collider, display, is_active, color, tags
        )

        self.path: str = path
        self.origin_position = copy.copy(origin_position)
        self.origin_size = copy.copy(origin_size)
        self.rotation = float(rotation)
        self.display: type[RenderImagePro] | None

    def start(self):
        imageobject_textures.load(self.path)


textobject_fonts = FontManager()


class TextObject(GameObject):
    """Класс объекта текста
    font_path - путь к файлу шрифта
    name - имя объекта
    text - текст объекта
    font_size - размер шрифта
    spacing - размер между соседними символами
    position - местоположение объекта
    size - размер объекта
    z_index - порядок отображения объекта (Объект с бóльшим z_index, будет
    отображаться поверх объекта с меньшим z_index)
    collider - коллайдер объекта
    display - класс отображения объекта
    is_active - активен ли объект. Если он неактивен, он не будет обновляться и отображаться
    color - цвет отображения объекта
    tags - теги объекта. По ним можно будет находить объекта, определять тип и состояние объекта
    """

    def __init__(
        self,
        font_path: str = "",
        name: str = "text",
        text: str = "Text",
        font_size: int = 11,
        spacing: int = 0,
        position: Vector2 = Vector2(0, 0),
        size: Vector2 = Vector2(0, 0),
        z_index: int = 0,
        collider: Collider | None = None,
        display: type[RenderText] | None = PyrayRenderText,
        is_active: bool = True,
        color: list[int] = None,
        tags: set[str] = None,
    ) -> None:
        super().__init__(
            name, position, size, z_index, collider, display, is_active, color, tags
        )

        self.path: str = font_path
        self.text: str = text
        self._font_size: int = int(font_size)
        self.spacing: int = int(spacing)
        self.display: type[RenderText] | None

    def load_font(self, font_size: int) -> None:
        """Загружает в память ширфт, который указан в поле path

        :param font_size: Размер шрифта
        :type font_size: int
        """

        textobject_fonts.load(self.path, font_size)

    def start(self):
        self.load_font(self._font_size)

    @property
    def font_size(self) -> int:
        """Размер шрифта"""
        return self._font_size

    @font_size.setter
    def font_size(self, val: int) -> None:
        self._font_size = val
        self.load_font(self._font_size)


class Camera:
    """Класс камеры. Отвечает за отображение игровых объектов и объектов интерфейса на экран.
    position - позиция камеры
    size - размер экрана, на который отображается камера
    scale - приближение камеры
    is_active - отображается ли камера"""

    def __init__(
        self,
        position: Vector2 = Vector2(0, 0),
        size: Vector2 = Vector2(0, 0),
        scale: float | int = 1,
        is_active: bool = True,
    ) -> None:
        self.position: Vector2 = copy.copy(position)
        self.size: Vector2 = copy.copy(size)
        self.scale: float = float(scale)
        self.is_active: bool = is_active

    def check_object(self, gameobject: GameObject) -> bool:
        """Проверяет, попадает ли объект в поле зрения камеры

        :param object: Объект, который нужно проверить
        :type object: GameObject
        :return: True, если объект попадает в поле зрения, иначе False
        :rtype: bool
        """

        obj_x1 = gameobject.position.x
        obj_x2 = gameobject.position.x + gameobject.size.x
        obj_y1 = gameobject.position.y
        obj_y2 = gameobject.position.y + gameobject.size.y

        camera_x1 = self.position.x
        camera_x2 = self.position.x + self.size.x / self.scale
        camera_y1 = self.position.y
        camera_y2 = self.position.y + self.size.y / self.scale

        if (
            obj_x2 > camera_x1
            and obj_x1 < camera_x2
            and obj_y2 > camera_y1
            and obj_y1 < camera_y2
        ):
            return True
        return False

    def get_mouse_position_screen(self) -> Vector2:
        return Vector2(pyray.get_mouse_x(), pyray.get_mouse_y())

    def get_mouse_position_world(self) -> Vector2:
        return self.screen_to_world_point(
            Vector2(pyray.get_mouse_x(), pyray.get_mouse_y())
        )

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

    def draw_gameobject_rect(self, gameobject: RectObject) -> None:
        """Отображает прямоугольник на экране

        :param object: Объект, который надо отобразить
        :type object: RectObject
        """

        position = self.world_to_screen_point(gameobject.position)
        size = self.world_to_screen_size(gameobject.size)

        gameobject.display.render(
            position.x, position.y, size.x, size.y, gameobject.color
        )

    def draw_gameobject_image(self, gameobject: ImageObject) -> None:
        """Отображает изображение на экране

        :param object: Объект, который надо отобразить
        :type object: ImageObject
        """

        position = self.world_to_screen_point(gameobject.position)
        scale = gameobject.scale * self.scale

        gameobject.display.render(
            position.x,
            position.y,
            scale,
            imageobject_textures[gameobject.path],
            gameobject.color,
        )

    def draw_gameobject_image_pro(self, gameobject: ProImageObject) -> None:
        """Отображает изображение с расширенными параметрами на экране

        :param object: Объект, который надо отобразить
        :type object: ProImageObject
        """

        position = self.world_to_screen_point(gameobject.position)
        size = self.world_to_screen_size(gameobject.size)

        gameobject.display.render(
            position,
            size,
            gameobject.origin_position,
            gameobject.origin_size,
            gameobject.rotation,
            imageobject_textures[gameobject.path],
            gameobject.color,
        )

    def draw_gameobject_text(self, gameobject: TextObject) -> None:
        """Отображает текст на экране

        :param object: Объект, который надо отобразить
        :type object: TextObject
        """

        position = self.world_to_screen_point(gameobject.position)
        font_size = gameobject.font_size * self.scale
        spacing = gameobject.spacing * self.scale

        gameobject.load_font(font_size)

        gameobject.display.render(
            position.x,
            position.y,
            gameobject.text,
            textobject_fonts[gameobject.path][int(font_size)],
            font_size,
            spacing,
            gameobject.color,
        )

    def draw_gameobject(self, gameobject: GameObject) -> None:
        """Отображает объект на экране

        :param object: Объект
        :type object: GameObject
        """

        if gameobject.display is None:
            return

        draw = {
            RenderRect: self.draw_gameobject_rect,
            RenderImage: self.draw_gameobject_image,
            RenderImagePro: self.draw_gameobject_image_pro,
            RenderText: self.draw_gameobject_text,
        }

        draw[gameobject.display.__base__](gameobject)

    def draw_uiobject_rect(self, uiobject: RectObject) -> None:
        """Отображает прямоугольник на экране

        :param uiobject: Объект, который надо отобразить
        :type uiobject: RectObject
        """

        uiobject.display.render(
            uiobject.position.x,
            uiobject.position.y,
            uiobject.size.x,
            uiobject.size.y,
            uiobject.color,
        )

    def draw_uiobject_image(self, uiobject: ImageObject) -> None:
        """Отображает изображение на экране

        :param uiobject: Объект, который надо отобразить
        :type uiobject: ImageObject
        """

        uiobject.display.render(
            uiobject.position.x,
            uiobject.position.y,
            uiobject.scale,
            imageobject_textures[uiobject.path],
            uiobject.color,
        )

    def draw_uiobject_image_pro(self, uiobject: ProImageObject) -> None:
        """Отображает изображение с расширенными параметрами на экране

        :param uiobject: Объект, который надо отобразить
        :type uiobject: ProImageObject
        """

        uiobject.display.render(
            uiobject.position,
            uiobject.size,
            uiobject.origin_position,
            uiobject.origin_size,
            uiobject.rotation,
            imageobject_textures[uiobject.path],
            uiobject.color,
        )

    def draw_uiobject_text(self, uiobject: TextObject) -> None:
        """Отображает текст на экране

        :param uiobject: Объект, который надо отобразить
        :type uiobject: TextObject
        """

        uiobject.display.render(
            uiobject.position.x,
            uiobject.position.y,
            uiobject.text,
            textobject_fonts[uiobject.path][uiobject.font_size],
            uiobject.font_size,
            uiobject.spacing,
            uiobject.color,
        )

    def draw_uiobject(self, uiobject: GameObject) -> None:
        """Отображает объект на экране

        :param uiobject: Объект
        :type uiobject: GameObject
        """

        if uiobject.display is None:
            return

        draw = {
            RenderRect: self.draw_uiobject_rect,
            RenderImage: self.draw_uiobject_image,
            RenderImagePro: self.draw_uiobject_image_pro,
            RenderText: self.draw_uiobject_text,
        }

        draw[uiobject.display.__base__](uiobject)
