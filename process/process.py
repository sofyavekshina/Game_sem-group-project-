"""Модуль игрового процесса"""

from baselogic.events import EventManager
from baselogic.fps import FPSmanager
from baselogic.math import Vector2
from baselogic.objects import GameObject, TextObject
from baselogic.scene import SceneManager


class GameTimer(GameObject):
    """Класс таймера игры, когда он истекает, игра заканчивается"""

    def __init__(
        self,
        time: int = 600,
        position=Vector2(),
        size=Vector2(),
        z_index=0,
        text_format: str = "Time left: {minutes}:{seconds}",
        is_active=True,
        color=None,
        tags=None,
    ):
        super().__init__(
            "timer", position, size, z_index, None, None, is_active, color, tags
        )

        self.time: int = int(time)
        self.text_format: str = text_format
        self.text = TextObject(
            "assets/Roboto-Regular.ttf",
            "timer text",
            text_format.format(
                minutes=f"{(self.time // 60):02}", seconds=f"{(self.time % 60):02}"
            ),
            20,
            0,
            Vector2(10, 15),
            Vector2(),
        )

    def awake(self):
        SceneManager().current_scene.uiobjects.add(self.text, False)

    def update(self):
        if (
            FPSmanager().get_frame() % FPSmanager().get_fps() == 0
            and FPSmanager().get_fps() != 0
        ):
            self.time -= 1
            self.text.text = self.text_format.format(
                minutes=f"{(self.time // 60):02}", seconds=f"{(self.time % 60):02}"
            )
        if self.time == 0:
            EventManager().game_over(win=True)
