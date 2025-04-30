"""Модуль с классами отображения объектов"""

import abc
from dataclasses import dataclass
from typing import Any
import pyray
from baselogic.math import Vector2


@dataclass
class Render(abc.ABC):
    """Абстрактный класс отображения объекта на экране"""

    @staticmethod
    @abc.abstractmethod
    def render() -> None:
        """Функция отображения обекта на экране"""


@dataclass
class RenderRect(Render):
    """Абстрактный класс отображения прямоугольника на экране"""

    @staticmethod
    @abc.abstractmethod
    def render(
        x: int | float = 0,
        y: int | float = 0,
        width: int | float = 0,
        height: int | float = 0,
        color: tuple = (0, 0, 0, 0),
    ) -> None:
        """Функция отображения прямоугольника на экране

        :param x: Координата x левого верхнего угла прямоугольника
        :type x: int
        :param y: Координата y левого верхнего угла прямоугольника
        :type y: int
        :param width: Ширина прямоугольника
        :type width: int
        :param height: Высота прямоугольника
        :type height: int
        :param color: Цвет прямоугольника
        :type color: tuple
        """


@dataclass
class RenderImage(Render):
    """Абстрактный класс отображения изображения на экране"""

    @staticmethod
    @abc.abstractmethod
    def render(
        x: int | float = 0,
        y: int | float = 0,
        scale: int | float = 0,
        image: Any = None,
        color: tuple = (0, 0, 0, 0),
    ) -> None:
        """Функция отображения изображения на экране

        :param x: Координата x левого верхнего угла изображения
        :type x: int
        :param y: Координата y левого верхнего угла изображения
        :type y: int
        :param scale: Масштаб изображения
        :type scale: int
        :param image: Изображение
        :type image: Any
        :param color: Цвет изображения
        :type color: tuple
        """


@dataclass
class RenderImagePro(Render):
    """Абстрактный класс отображения изображения с расширенными параметрами на экране"""

    @staticmethod
    @abc.abstractmethod
    def render(
        dest_pos: Vector2 = Vector2(),
        dest_size: Vector2 = Vector2(),
        origin_pos: Vector2 = Vector2(),
        origin_size: Vector2 = Vector2(),
        rotation: float = 0,
        image: Any = None,
        color: tuple = (0, 0, 0, 0),
    ) -> None:
        """Функция отображения изображения с расширенными параметрами на экране

        :param dest_pos: Позиция на экране
        :type dest_pos: Vector2
        :param dest_size: Размер на экране
        :type dest_size: Vector2
        :param origin_pos: Позиция взятой части изображения
        :type origin_pos: Vector2
        :param origin_size: Размер взятой части изображения
        :type origin_size: Vector2
        :param rotation: Поворот изображения
        :type rotation: float
        :param image: Изображение
        :type image: Any
        :param color: Цвет изображения
        :type color: tuple
        """


@dataclass
class RenderText(Render):
    """Абстрактный класс отображения текста на экране"""

    @staticmethod
    @abc.abstractmethod
    def render(
        x: int | float = 0,
        y: int | float = 0,
        text: str = "",
        font: Any = None,
        font_size: int | float = 0,
        spacing: int | float = 0,
        color: tuple = (0, 0, 0, 0),
    ) -> None:
        """Функция отображения текста на экране

        :param x: Координата x левого верхнего угла текста
        :type x: int | float
        :param y: Координата y левого верхнего угла текста
        :type y: int | float
        :param text: Текст
        :type text: str
        :param font: Шрифт
        :type font: Any
        :param font_size: Размер шрифта
        :type font_size: int | float
        :param spacing: Расстояние между символами
        :type spacing: int | float
        :param color: Цвет
        :type color: tuple
        """


@dataclass
class PyrayRenderRect(RenderRect):
    """Класс отображения прямоугольника на экране с помощью библиотеки pyray"""

    @staticmethod
    def render(x=0, y=0, width=0, height=0, color=(0, 0, 0, 0)):
        pyray.draw_rectangle(int(x), int(y), int(width), int(height), color)


@dataclass
class PyrayRenderImage(RenderImage):
    """Класс отображения изображения на экране с помощью библиотеки pyray"""

    @staticmethod
    def render(x=0, y=0, scale=0, image=None, color=(0, 0, 0, 0)):
        pyray.draw_texture_ex(image, (x, y), 0, float(scale), color)


@dataclass
class PyrayRenderImagePro(RenderImagePro):
    """Класс отображения изображения с расширенными
    параметрами на экране с помощью библиотеки pyray"""

    @staticmethod
    def render(
        dest_pos=Vector2(),
        dest_size=Vector2(),
        origin_pos=Vector2(),
        origin_size=Vector2(),
        rotation=0,
        image=None,
        color=(0, 0, 0, 0),
    ):
        pyray.draw_texture_pro(
            image,
            (origin_pos.x, origin_pos.y, origin_size.x, origin_size.y),
            (dest_pos.x, dest_pos.y, dest_size.x, dest_size.y),
            (0, 0),
            rotation,
            color,
        )


@dataclass
class PyrayRenderText(RenderText):
    """Класс отображения текста на экране с помощью библиотеки pyray"""

    @staticmethod
    def render(
        x=0, y=0, text="", font=None, font_size=0, spacing=0, color=(0, 0, 0, 0)
    ):
        pyray.draw_text_ex(font, text, (x, y), font_size, spacing, color)
