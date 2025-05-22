"""Модуль с классом полосы здоровья"""

from copy import copy
from baselogic.math import Vector2
from baselogic.objects import RectObject
from baselogic.render import PyrayRenderRect
from baselogic.scene import SceneManager


class HealthBar(RectObject):
    def __init__(
        self,
        max_health: int = 1,
        health: int = 1,
        position=Vector2(),
        size=Vector2(50, 6),
        border_size: float = 1,
        z_index=7,
        is_active=True,
        bg_color=None,
        health_color: list[int] = None,
        tags=None,
    ):
        super().__init__(
            "health bar",
            position,
            size,
            z_index,
            None,
            PyrayRenderRect,
            is_active,
            bg_color,
            tags,
        )

        self.max_health: int = int(max_health)
        self.health: int = int(health)
        self.border_size: float = float(border_size)
        self.bar: RectObject = RectObject(
            "health bar health",
            self.position + border_size,
            self.size - border_size * 2,
            z_index + 1,
            None,
            self.display,
            self.is_active,
            [255, 1, 20, 255] if health_color is None else copy(health_color),
            None,
        )

        self.add_tag("health-bar", "health")

    def awake(self):
        SceneManager().current_scene.objects.add(self.bar, False)

    def update(self):
        self.color[3] = 255 if self.health != self.max_health else 0
        self.bar.color[3] = self.color[3]
        self.bar._position = self._position + self.border_size
        self.bar.is_active = self.is_active
        self.bar._size = self._size - self.border_size * 2
        self.bar._size.x = self.bar._size.x * (self.health / self.max_health)

    def end(self) -> None:
        self.is_active = False
        self.bar.is_active = False
        self.add_tag("delete")
        self.bar.add_tag("delete")
