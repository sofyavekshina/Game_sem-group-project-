from abstract_ui import Pyray_UI, UIParams, RenderType
import pyray
from typing import Dict, Any

class Text(Pyray_UI):
    """
    Класс для отображения текста с использованием Pyray.
    """

    def __init__(self, params: UIParams, text: str, font_size: int, color: pyray.Color):
        super().__init__(params)
        self.text = text
        self.font_size = font_size
        self.color = color

    def draw(self, *args: Any, **kwargs: Any) -> None:
        pyray.draw_text(self.text, int(self.params.x), int(self.params.y), self.font_size, self.color)

class Block(Pyray_UI):
    """
    Класс для отображения блока (прямоугольника) с использованием Pyray.
    """

    def __init__(self, params: UIParams, color: pyray.Color):
        super().__init__(params)
        self.color = color

    def draw(self, *args: Any, **kwargs: Any) -> None:
        self._draw_rect({'color': self.color})

class Button(Pyray_UI, Block, Text):
    """
    Класс для отображения кнопки, объединяющей блок и текст с использованием Pyray.
    Использует множественное наследование от Pyray_UI, Block и Text.
    """

    def __init__(self, params: UIParams, text: str, font_size: int, text_color: pyray.Color, block_color: pyray.Color):
        Pyray_UI.__init__(self, params)
        Block.__init__(self, params, block_color)
        Text.__init__(self, params, text, font_size, text_color)

    def draw(self, *args: Any, **kwargs: Any) -> None:
        Block.draw(self)
        Text.draw(self)