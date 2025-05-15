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
from buildings import Building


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


class Adder(GameObject):
    """Класс добавления задния"""

    def __init__(
        self,
        name="object",
        position=Vector2(),
        size=Vector2(),
        z_index=0,
        collider=None,
        display=None,
        is_active=True,
        color=None,
        tags=None,
    ):
        super().__init__(
            name, position, size, z_index, collider, display, is_active, color, tags
        )

        self.placing: bool = False

    def update(self):
        """update"""
        if (
            pyray.is_mouse_button_pressed(pyray.MouseButton.MOUSE_BUTTON_RIGHT)
            and not self.placing
        ):
            self.placing = True
            building = Building(
                "textures/teamushroomvat1.png", size_tiles=Vector2Int(4, 3)
            )
            SceneManager().current_scene.objects.add(building, False)
            building.start()
        if pyray.is_mouse_button_pressed(pyray.MouseButton.MOUSE_BUTTON_LEFT):
            self.placing = False


def main() -> None:
    """Главная функция, в которой создаются сущности сцен, игровых объектов и объектов интерфейса"""

    x = 63
    y = 63

    window_size = Vector2(800, 600)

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
    scene1.objects.add(Adder())
    manager.add_scene(scene1)
    manager.change_scene("scene1")

    while not pyray.window_should_close():
        if fpsmanager.tick():
            manager.current_scene.update()
            pyray.begin_drawing()
            pyray.clear_background((0, 0, 0, 255))
            manager.current_scene.draw()
            pyray.end_drawing()


if __name__ == "__main__":
    main()
