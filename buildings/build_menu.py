"""Модуль с классами для меню строительства"""

from copy import copy, deepcopy
import pyray
from baselogic.events import event, use_events
from baselogic.math import Vector2
from baselogic.objects import ImageObject, RectObject, TextObject
from baselogic.render import PyrayRenderImage, PyrayRenderRect
from baselogic.scene import SceneManager
from buildings.buildings import Building
from coins.coins import CoinCounter
from field.field import Field


class BuildButtonImage(ImageObject):
    """Клас картинки на кнопке постройки здания"""

    def __init__(
        self,
        build_button_size: float = 50,
        build_button_position: Vector2 = Vector2(),
        path="",
        is_active=True,
    ):
        super().__init__(
            path,
            "build image",
            Vector2(),
            1,
            2,
            None,
            PyrayRenderImage,
            is_active,
            None,
            None,
        )

        self.build_button_size: float = build_button_size
        self.build_button_position: Vector2 = copy(build_button_position)

        self.add_tag("build-image", "no-hover")

    def start(self):
        """start"""
        super().start()
        # Добавляем проверку для предотвращения деления на ноль
        max_size = max(self.size.x, self.size.y)
        if max_size > 0:
            self.scale = self.build_button_size / max_size
        else:
            # Если текстура не загрузилась, используем масштаб по умолчанию
            self.scale = 1.0
        self._position = Vector2(
            (
                self.build_button_position.x
                + self.build_button_size / 2
                - self._size.x / 2
            ),
            (
                self.build_button_position.y
                + self.build_button_size / 2
                - self._size.y / 2
            ),
        )


class BuildButtonText(RectObject):
    def __init__(
        self,
        font_path: str = "",
        text: str = "",
        size=Vector2(),
        font_size: float = 15,
        spacing: float = 0,
        is_active=False,
        color=None,
        text_color: list[int] = None,
    ):
        super().__init__(
            "build text field",
            Vector2(),
            size,
            0,
            None,
            PyrayRenderRect,
            is_active,
            color,
            None,
        )

        self.text: TextObject = TextObject(
            font_path,
            "build text",
            text,
            font_size,
            spacing,
            z_index=1,
            is_active=is_active,
            color=text_color,
        )

    def awake(self):
        self.text.position = self.position + 5
        SceneManager().current_scene.uiobjects.add(self.text, False)


@use_events
class BuildButton(RectObject):
    """Класс кнопки постройки здания"""

    def __init__(
        self,
        building: Building = None,
        keyboard_build_button: pyray.KeyboardKey = None,
        text: BuildButtonText = BuildButtonText(),
        border_size: float = 5,
        position=Vector2(),
        size: float = 50,
        is_active=True,
        can_buy_color: list[int] = None,
        cannot_buy_color: list[int] = None,
    ):
        super().__init__(
            "build button",
            position,
            Vector2(size, size),
            1,
            None,
            PyrayRenderRect,
            is_active,
            can_buy_color,
            None,
        )

        self.building: Building = building

        self.image: BuildButtonImage = BuildButtonImage(
            self.size.x, self.position, building.path
        )
        self.text: BuildButtonText = text
        self.text.position = Vector2(
            self.position.x + (self.size.x / 2) - (self.text.size.x / 2),
            self.position.y - self.text.size.y - border_size * 2,
        )
        self.build_button: pyray.MouseButton = pyray.MouseButton.MOUSE_BUTTON_LEFT
        self.build_keyboard_button: pyray.KeyboardKey = keyboard_build_button
        self.coins: CoinCounter
        self.can_buy_color: list[int] = (
            [100, 200, 100, 255] if can_buy_color is None else copy(can_buy_color)
        )
        self.cannot_buy_color: list[int] = (
            [200, 100, 100, 255] if cannot_buy_color is None else copy(cannot_buy_color)
        )
        self._is_building = False

        self.no_copy.append("coins")
        self.add_tag("build-button")

    def awake(self):
        """awake"""
        SceneManager().current_scene.uiobjects.add(self.image, False)
        SceneManager().current_scene.uiobjects.add(self.text, False)
        self.coins = SceneManager().current_scene.uiobjects.get_first_by_tag("coins")

    def update(self):
        """update"""
        if (
            pyray.is_key_pressed(self.build_keyboard_button)
            and self.coins.coins >= self.building.price
            and not self._is_building
        ):
            self.coins.coins -= self.building.price
            building = deepcopy(self.building)
            SceneManager().current_scene.objects.add(building, False)

        if self.coins.coins >= self.building.price:
            self.color = self.can_buy_color
        else:
            self.color = self.cannot_buy_color

    def on_hover_enter(self, cursor_position):
        """on_hover_enter"""
        self.text.is_active = True
        self.text.text.is_active = True

    def on_hover_exit(self, cursor_position):
        """on_hover_exit"""
        self.text.is_active = False
        self.text.text.is_active = False

    @event
    def building_event(self, is_building: bool) -> None:
        """Событие, которое определяет, строится сейчас здание или нет

        :param is_building: True, если строится, иначе False
        :type is_building: bool
        """
        self._is_building = is_building

    def on_hover_stay(self, cursor_position):
        """on_hover_stay"""
        if (
            pyray.is_mouse_button_pressed(self.build_button)
            and self.coins.coins >= self.building.price
            and not self._is_building
        ):
            self.coins.coins -= self.building.price
            building = deepcopy(self.building)
            SceneManager().current_scene.objects.add(building, False)


class BuildMenu(RectObject):
    """Класс меню постройки здания"""

    def __init__(
        self,
        position=Vector2(),
        button_size: float = 50,
        border_size: float = 5,
        can_buy_color: list[int] = None,
        cannot_buy_color: list[int] = None,
        is_active=True,
        color=None,
    ):
        super().__init__(
            "build menu",
            position,
            Vector2(border_size, border_size * 2 + button_size),
            0,
            None,
            PyrayRenderRect,
            is_active,
            color,
            None,
        )

        self.build_buttons: list[BuildButton] = []
        self.button_size: float = float(button_size)
        self.can_buy_color: list[int] = (
            [100, 200, 100, 255] if can_buy_color is None else copy(can_buy_color)
        )
        self.cannot_buy_color: list[int] = (
            [200, 100, 100, 255] if cannot_buy_color is None else copy(cannot_buy_color)
        )
        self.border_size: float = float(border_size)

        self.add_tag("build-menu")

    def add_building(self, building: Building, text: BuildButtonText) -> None:
        """Добавить кнопку добавления здания

        :param building: Здание
        :type building: Building
        """

        build_button = BuildButton(
            building,
            len(self.build_buttons) + 49,
            text,
            self.border_size,
            Vector2(
                self.position.x
                + (self.border_size + self.button_size) * len(self.build_buttons)
                + self.border_size,
                self.position.y + self.border_size,
            ),
            self.button_size,
            self.is_active,
            self.can_buy_color,
            self.cannot_buy_color,
        )
        self.build_buttons.append(build_button)
        self._size.x += self.button_size + self.border_size
        SceneManager().current_scene.uiobjects.add(build_button, False)


class SellBuilding(RectObject):
    """Класс кнопки продажи здания"""

    def __init__(
        self,
        position=Vector2(),
        size=Vector2(),
        color=None,
        is_active=True,
    ):
        super().__init__(
            "sell building button",
            position,
            size,
            0,
            None,
            PyrayRenderRect,
            is_active,
            color,
            None,
        )

        self.text: TextObject = TextObject(
            "assets/Roboto-Regular.ttf",
            "sell building text",
            "Sell",
            20,
            0,
            self.position + self.size / 2,
            self.size,
            1,
        )
        self.text.add_tag("no-hover")
        self.sell_button: pyray.MouseButton = pyray.MouseButton.MOUSE_BUTTON_LEFT
        self.sell_keyboard_button: pyray.KeyboardKey = pyray.KeyboardKey.KEY_E
        self.field: Field
        self.coins: CoinCounter

        self.no_copy += ["field", "coins"]
        self.add_tag("sell-building-button")

    def awake(self):
        """awake"""
        self.field = SceneManager().current_scene.objects.get_first_by_tag("field")
        self.coins = SceneManager().current_scene.uiobjects.get_first_by_tag("coins")
        SceneManager().current_scene.uiobjects.add(self.text, False)

    def update(self):
        """update"""
        if pyray.is_key_pressed(self.sell_keyboard_button):
            while len(self.field.selected_units):
                unit = self.field.selected_units[0]
                self.coins.coins += unit.price // 2
                unit.destroy()
                self.field.selected_units.objects.pop(0)

        if len(self.field.selected_units) > 0:
            self.display = PyrayRenderRect
            self.text.is_active = True
        else:
            self.display = None
            self.text.is_active = False

    def on_hover_stay(self, cursor_position):
        """on_hover_stay"""
        if pyray.is_mouse_button_pressed(self.sell_button):
            while len(self.field.selected_units):
                unit = self.field.selected_units[0]
                self.coins.coins += unit.price // 2
                unit.destroy()
                self.field.selected_units.objects.pop(0)
