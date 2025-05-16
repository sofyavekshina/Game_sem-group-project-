"""Файл с демонстрацией работы базовой логики"""

from random import randint
import sys
import os
import pyray

sys.path.append(os.getcwd())

from baselogic.colliders import Collider
from baselogic.math import Vector2, Vector2Int
from baselogic.objects import Camera, GameObject, RectObject
from baselogic.render import PyrayRenderRect
from baselogic.scene import Scene, SceneManager
from baselogic.utils import CameraMover
from baselogic.fps import FPSmanager
from field.field import Field
from coins.coins import CoinCounter
from buildings import Building
from build_menu import BuildMenu


class Selectable(RectObject):
    """Класс прямоугольника, который можно выбрать"""

    def __init__(
        self,
        name="rectangle",
        position=Vector2(),
        size=Vector2(),
        z_index=0,
        collider=Collider(Vector2(0, 0), Vector2(1, 1), 0),
        display=PyrayRenderRect,
        is_active=True,
        color=None,
        tags=None,
    ):
        super().__init__(
            name, position, size, z_index, collider, display, is_active, color, tags
        )

        self.add_tag("unit", "selectable")

    def update(self):
        """update"""
        if self.check_tag("selected"):
            self.color[3] = 255
        else:
            self.color[3] = 80


def main() -> None:
    """Главная функция, в которой создаются сущности сцен, игровых объектов и объектов интерфейса"""

    x = 63
    y = 63

    window_size = Vector2(800, 600)

    pyray.set_trace_log_level(4)
    pyray.init_window(int(window_size.x), int(window_size.y), "game")

    manager = SceneManager()
    fpsmanager = FPSmanager()
    fpsmanager.set_fps(60)
    fpsmanager.rare_event_frames = 5

    scene1 = Scene(name="scene1", camera=Camera(size=window_size))

    scene1.objects.add(Field(field_size=Vector2Int(x, y)))
    for _ in range((x + y) // 2 + 1):
        scene1.objects.add(
            Selectable(
                name="rect",
                position=Vector2(
                    randint(0, x - 1) * 16 + 1, randint(0, y - 1) * 16 + 1
                ),
                size=Vector2(15, 15),
                color=[233, 67, 105, 255],
            )
        )
    scene1.objects.add(
        CameraMover(max_scale=4, min_scale=1.5, max_bound=Vector2(16 * x, 16 * y))
    )
    scene1.uiobjects.add(
        CoinCounter(position=Vector2(window_size.x - 350, window_size.y - 50))
    )

    build_menu = BuildMenu(button_size=70, border_size=5)
    build_menu.position = Vector2(10, window_size.y - 10 - build_menu.size.y)

    manager.add_scene(scene1)
    manager.change_scene("scene1")

    build_menu.add_building(
        Building(
            "textures/teamushroomvat1.png",
            size_tiles=Vector2Int(4, 3),
            max_health=12,
            price=2,
        )
    )
    build_menu.add_building(
        Building(
            "textures/turbine1.png", size_tiles=Vector2Int(3, 4), max_health=50, price=8
        )
    )
    build_menu.add_building(
        Building(
            "textures/thermoelectricgenerator1.png",
            size_tiles=Vector2Int(2, 3),
            max_health=5,
            price=1,
        )
    )
    scene1.uiobjects.add(build_menu, False)

    while not pyray.window_should_close():
        if fpsmanager.tick():
            manager.current_scene.update()
            pyray.begin_drawing()
            pyray.clear_background((0, 0, 0, 255))
            manager.current_scene.draw()
            pyray.end_drawing()


if __name__ == "__main__":
    main()
