from abc import ABC, abstractmethod
from typing import Dict, Any, Tuple
from enum import Enum
from dataclasses import dataclass
from baselogic.render import PyrayRenderRect, PyrayRenderCircle, PyrayRenderImage
import pyray
import raylib
import raylib.colors

class RenderType(Enum):
    """
    Enum для типов отрисовки UI-элементов.
    """
    RECT = 'rect'
    CIRCLE = 'circle'
    IMAGE = 'image'

@dataclass
class UIParams:
    """
    Dataclass для хранения параметров UI-элемента.
    """
    x: float
    y: float
    width: float
    height: float

class Abstract_UI(ABC):
    """
    Абстрактный базовый класс для пользовательского интерфейса (UI).
    Определяет общий интерфейс для всех UI-элементов.
    """

    @abstractmethod
    def on_click(self, pos: Tuple[int, int]) -> bool:
        """
        Определяет, реагирует ли UI-элемент на клик в указанной позиции.

        :param pos: Кортеж (x, y), представляющий координаты клика.
        :return: True, если клик находится в пределах элемента, иначе False.
        """
        pass

    @abstractmethod
    def draw(self, *args: Any, **kwargs: Any) -> None:
        """
        Абстрактный метод для отрисовки UI-элемента.
        Должен быть реализован в подклассах.

        :param args: Аргументы для отрисовки.
        :param kwargs: Именованные аргументы для отрисовки.
        """
        pass

class Pyray_UI(Abstract_UI):
    """
    Конкретный класс для реализации UI-элемента с использованием библиотеки Pyray.
    Наследует абстрактный класс Abstract_UI и реализует его методы.
    """

    def __init__(self, params: UIParams):
        """
        Инициализирует UI-элемент с указанными параметрами.

        :param params: Параметры UI-элемента (координаты и размеры).
        """
        self.params = params

    def on_click(self, pos: Tuple[int, int]) -> bool:
        """
        Обрабатывает событие клика на основе абсолютных координат.
        Возвращает True, если клик произошел в пределах элемента.

        :param pos: Кортеж (x, y), представляющий координаты клика.
        :return: True, если клик находится в пределах элемента, иначе False.
        """
        click_x, click_y = pos
        return (self.params.x <= click_x <= self.params.x + self.params.width and
                self.params.y <= click_y <= self.params.y + self.params.height)

    def draw(self, *args: Any, **kwargs: Any) -> None:
        """
        Отрисовывает UI-элемент на экране в зависимости от переданных параметров.

        Поддерживает отрисовку:
        - Прямоугольника, если передан render_type=RenderType.RECT и параметры в 'params'.
        - Круга, если передан render_type=RenderType.CIRCLE и параметры в 'params'.
        - Изображения, если передан render_type=RenderType.IMAGE и параметры в 'params'.

        :param args: Аргументы для отрисовки.
        :param kwargs: Именованные аргументы для отрисовки.
                      Обязательные ключи:
                      - 'render_type': Тип отрисовки (RenderType.RECT, RenderType.CIRCLE, RenderType.IMAGE).
                      - 'params': Словарь с параметрами для отрисовки.
        """
        render_type = kwargs.get('render_type')
        params = kwargs.get('params', {})

        if render_type == RenderType.RECT:
            self._draw_rect(params)
        elif render_type == RenderType.CIRCLE:
            self._draw_circle(params)
        elif render_type == RenderType.IMAGE:
            self._draw_image(params)
        else:
            raise ValueError("Invalid render_type provided.")

    def _draw_rect(self, rect_params: Dict[str, Any]) -> None:
        """
        Отрисовывает прямоугольник.

        :param rect_params: Словарь с параметрами для отрисовки прямоугольника.
                            Обязательный ключ: 'color' (цвет прямоугольника).
        """
        if 'color' not in rect_params:
            raise ValueError("Missing 'color' parameter for rectangle rendering.")
        PyrayRenderRect.render(self.params.x, self.params.y, self.params.width, self.params.height, rect_params['color'])

    def _draw_circle(self, circle_params: Dict[str, Any]) -> None:
        """
        Отрисовывает круг.

        :param circle_params: Словарь с параметрами для отрисовки круга.
                             Обязательный ключ: 'color' (цвет круга).
        """
        if 'color' not in circle_params:
            raise ValueError("Missing 'color' parameter for circle rendering.")
        center_x = self.params.x + self.params.width / 2
        center_y = self.params.y + self.params.height / 2
        radius = min(self.params.width, self.params.height) / 2
        PyrayRenderCircle.render(center_x, center_y, radius, circle_params['color'])

    def _draw_image(self, image_params: Dict[str, Any]) -> None:
        """
        Отрисовывает изображение.

        :param image_params: Словарь с параметрами для отрисовки изображения.
                             Обязательные ключи: 'scale', 'image', 'color'.
        """
        required_keys = ['scale', 'image', 'color']
        for key in required_keys:
            if key not in image_params:
                raise ValueError(f"Missing '{key}' parameter for image rendering.")
        PyrayRenderImage.render(self.params.x, self.params.y, image_params['scale'], image_params['image'], image_params['color'])