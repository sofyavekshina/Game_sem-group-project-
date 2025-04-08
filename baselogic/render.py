"""Модуль с классами отображения объектов"""

import abc
from typing import Any
import pyray
from baselogic.math import Vector2

class Render(abc.ABC):
    @staticmethod
    @abc.abstractmethod
    def render() -> None:
        """Функция отображения обекта на экране"""

class RenderRect(Render):
    @staticmethod
    @abc.abstractmethod
    def render(x: int | float, y: int | float, width: int | float, height: int | float, color: tuple) -> None:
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

class RenderCircle(Render):
    @staticmethod
    @abc.abstractmethod
    def render(x: int | float, y: int | float, radius: int | float, color: tuple) -> None:
        """Функция отображения круга на экране

        :param x: Координата x центра круга
        :type x: int
        :param y: Координата y центра круга
        :type y: int
        :param radius: Радиус круга
        :type radius: int
        :param color: Цвет круга
        :type color: tuple
        """

class RenderImage(Render):
    @staticmethod
    @abc.abstractmethod
    def render(x: int | float, y: int | float, scale: int | float, image: Any, color: tuple) -> None:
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

class RenderImagePro(Render):
    @staticmethod
    @abc.abstractmethod
    def render(dest_pos: Vector2, dest_size: Vector2, origin_pos: Vector2, origin_size: Vector2, rotation: float, image: Any, color: tuple) -> None:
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

class RenderText(Render):
    @staticmethod
    @abc.abstractmethod
    def render(x: int | float, y: int | float, text: str, font: Any, font_size: int | float, spacing: int | float, color: tuple) -> None:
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

class PyrayRenderRect(RenderRect):
    @staticmethod
    def render(x, y, width, height, color):
        pyray.draw_rectangle(int(x), int(y), int(width), int(height), color)


class PyrayRenderCircle(RenderCircle):
    @staticmethod
    def render(x, y, radius, color):
        pyray.draw_circle(int(x), int(y), int(radius), color)

class PyrayRenderImage(RenderImage):
    @staticmethod
    def render(x, y, scale, image, color):
        pyray.draw_texture_ex(image, (x, y), 0, float(scale), color)

class PyrayRenderImagePro(RenderImagePro):
    @staticmethod
    def render(dest_pos, dest_size, origin_pos, origin_size, rotation, image, color):
        pyray.draw_texture_pro(image, (origin_pos.x, origin_pos.y, origin_size.x, origin_size.y), (dest_pos.x, dest_pos.y, dest_size.x, dest_size.y), (0, 0), rotation, color)

class PyrayRenderText(RenderText):
    @staticmethod
    def render(x, y, text, font, font_size, spacing, color):
        pyray.draw_text_ex(font, text, (x, y), font_size, spacing, color)