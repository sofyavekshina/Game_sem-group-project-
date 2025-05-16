"""Модуль с классами для меню строительства"""

from copy import copy, deepcopy
import pyray
from baselogic.math import Vector2
from baselogic.objects import ImageObject, RectObject, TextObject
from baselogic.render import PyrayRenderImage, PyrayRenderRect, PyrayRenderText
from baselogic.scene import SceneManager
from buildings import Building, BuildState
from coins.coins import CoinCounter


class BuildButtonImage(ImageObject):
    """Клас картинки на кнопке постройки здания"""

    def __init__(
        self,
        build_button_size: float = 50,
        build_button_position: Vector2 = Vector2(),
        path="",
        name="build image",
        position=Vector2(),
        scale=1,
        z_index=2,
        display=PyrayRenderImage,
        is_active=True,
        color=None,
        tags=None,
    ):
        super().__init__(
            path,
            name,
            position,
            scale,
            z_index,
            None,
            display,
            is_active,
            color,
            tags,
        )

        self.build_button_size: float = build_button_size
        self.build_button_position: Vector2 = copy(build_button_position)

        self.add_tag("build-image", "no-hover")

    def start(self):
        """start"""
        super().start()
        self.scale = self.build_button_size / max(self.size.x, self.size.y)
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


class BuildButton(RectObject):
    """Класс кнопки постройки здания"""

    def __init__(
        self,
        building: Building = None,
        name="build button",
        position=Vector2(),
        size: float = 50,
        z_index=1,
        display=PyrayRenderRect,
        is_active=True,
        can_buy_color: list[int] = None,
        cannot_buy_color: list[int] = None,
        tags=None,
    ):
        super().__init__(
            name,
            position,
            Vector2(size, size),
            z_index,
            None,
            display,
            is_active,
            can_buy_color,
            tags,
        )

        self.building: Building = building

        self.image: BuildButtonImage = BuildButtonImage(
            self.size.x, self.position, building.path
        )
        self.text: TextObject = TextObject(
            font_size=15,
            font_path="assets/Roboto-Regular.ttf",
            text=f"Price: {self.building.price}\nHealth: {self.building.health}",
            position=self.position,
            spacing=1,
            z_index=2,
            color=[0, 0, 0, 255],
        )
        self.text.position += Vector2(3, 5 + self.size.y)
        self.objects_added: bool = False
        self.build_button: pyray.MouseButton = pyray.MouseButton.MOUSE_BUTTON_LEFT
        self.coins: CoinCounter
        self.can_buy_color: list[int] = (
            [100, 200, 100, 255] if can_buy_color is None else copy(can_buy_color)
        )
        self.cannot_buy_color: list[int] = (
            [200, 100, 100, 255] if cannot_buy_color is None else copy(cannot_buy_color)
        )

        self.no_copy.append("coins")
        self.add_tag("build-button")

    def start(self):
        """start"""
        if not self.objects_added:
            SceneManager().current_scene.uiobjects.add(self.image, False)
            self.image.start()
            SceneManager().current_scene.uiobjects.add(self.text, False)
            self.text.start()
            self.objects_added = True
        self.coins = SceneManager().current_scene.uiobjects.get_first_by_tag("coins")

    def update(self):
        """update"""
        if self.coins.coins >= self.building.price:
            self.color = self.can_buy_color
        else:
            self.color = self.cannot_buy_color

    def on_hover(self, cursor_position):
        """on_hover"""
        if (
            pyray.is_mouse_button_pressed(self.build_button)
            and self.coins.coins >= self.building.price
            and not BuildState().is_building
        ):
            self.coins.coins -= self.building.price
            building = deepcopy(self.building)
            SceneManager().current_scene.objects.add(building, False)
            building.start()


class BuildMenu(RectObject):
    """Класс меню постройки здания"""

    def __init__(
        self,
        name="build menu",
        position=Vector2(),
        button_size: float = 50,
        can_buy_color: list[int] = None,
        cannot_buy_color: list[int] = None,
        border_size: float = 5,
        text_height: float = 35,
        z_index=0,
        display=PyrayRenderRect,
        is_active=True,
        color=None,
        tags=None,
    ):
        super().__init__(
            name,
            position,
            Vector2(border_size, border_size * 2 + button_size + text_height),
            z_index,
            None,
            display,
            is_active,
            color,
            tags,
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

    def add_building(self, building: Building) -> None:
        """Добавить кнопку добавления здания

        :param building: Здание
        :type building: Building
        """

        build_button = BuildButton(
            building,
            size=self.button_size,
            position=Vector2(
                self.position.x
                + (self.border_size + self.button_size) * len(self.build_buttons)
                + self.border_size,
                self.position.y + self.border_size,
            ),
            can_buy_color=self.can_buy_color,
            cannot_buy_color=self.cannot_buy_color,
        )
        self.build_buttons.append(build_button)
        self._size.x += self.button_size + self.border_size
        SceneManager().current_scene.uiobjects.add(build_button, False)
        build_button.start()
