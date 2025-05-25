"""Модуль с классами для монет"""

from baselogic.fps import FPSmanager
from baselogic.math import Vector2
from baselogic.objects import TextObject
from baselogic.render import PyrayRenderText


class CoinCounter(TextObject):
    def __init__(
        self,
        init_coins: int = 20,
        time: int = 60,
        coins_per_time_fix: int = 15,
        coins_per_time_mult: int = 5,
        font_path="assets/Roboto-Regular.ttf",
        name="coin counter",
        font_size=20,
        spacing=0,
        position=Vector2(),
        size=Vector2(),
        z_index=0,
        display=PyrayRenderText,
        is_active=True,
        color=None,
        tags=None,
    ):
        super().__init__(
            font_path,
            name,
            str(init_coins),
            font_size,
            spacing,
            position,
            size,
            z_index,
            None,
            display,
            is_active,
            color,
            tags,
        )

        self.coins: int = int(init_coins)
        self.time: int = int(time * FPSmanager().get_fps())
        self.coins_ptf: int = int(coins_per_time_fix)
        self.coins_ptm: int = int(coins_per_time_mult)
        self.text_template = (
            "Coins: {coins}. {new_coins} coins will be added in {time} seconds"
        )

        self.add_tag("coin-counter", "coins")

    def update(self):
        """update"""
        frame = FPSmanager().get_frame()
        self.text = self.text_template.format(
            coins=self.coins,
            new_coins=self.coins_ptf + (frame // self.time + 1) * self.coins_ptm,
            time=(self.time - frame % self.time) // FPSmanager().get_fps(),
        )
        if frame != 0 and frame % self.time == 0:
            self.coins += self.coins_ptf + (frame // self.time) * self.coins_ptm
