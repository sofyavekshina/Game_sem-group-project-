"""Файл с демонстрацией работы зданий"""

from random import randint
import sys
import os
import pyray

from nonabstract.bomb import Bomb, LargeBomb, SmallBomb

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
from buildings.buildings import Building, MainBuilding
from buildings.build_menu import BuildButtonText, BuildMenu, SellBuilding
from mushrooms.population_manager import MushroomPopulationManager
from mushrooms import get_coefficient
from moving import get
import g_field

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
    fpsmanager.set_fps(30)
    fpsmanager.rare_event_frames = 5
    
    # Инициализируем систему коэффициентов грибов
    from mushrooms import get_coefficient
    get_coefficient.request("start")
    
    # Инициализируем систему движения
    get.request("start")
    
    mushroomsmanager = MushroomPopulationManager(g_field.scene1)

    #scene1 = Scene(name="scene1", camera=Camera(size=window_size))

    g_field.scene1.objects.add(Field(field_size=Vector2Int(x, y)))
    """for _ in range((x + y) // 2 + 1):
        g_field.scene1.objects.add(
            Selectable(
                name="rect",
                position=Vector2(
                    randint(0, x - 1) * 16 + 1, randint(0, y - 1) * 16 + 1
                ),
                size=Vector2(15, 15),
                color=[233, 67, 105, 255],
            )
        )"""
    g_field.scene1.objects.add(
        CameraMover(max_scale=4, min_scale=1.5, max_bound=Vector2(16 * x, 16 * y))
    )
    g_field.scene1.uiobjects.add(CoinCounter(position=Vector2(window_size.x - 350, 15)))

    sell_button = SellBuilding(
        Vector2(window_size.x - 60, window_size.y - 60),
        Vector2(50, 50),
        [230, 100, 100, 255],
    )
    sell_button.text.position -= Vector2(14, 9)
    g_field.scene1.uiobjects.add(sell_button, False)

    build_menu = BuildMenu(button_size=70, border_size=5)
    build_menu.position = Vector2(10, window_size.y - 10 - build_menu.size.y)

    manager.add_scene(g_field.scene1)
    manager.change_scene("scene1")

    build_menu.add_building(
        Building("textures/thermoelectricgenerator1.png", 5, 1, Vector2Int(2, 3)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            "Price: 1\nHealth: 5",
            Vector2(90, 50),
            20,
            1,
            text_color=[0, 0, 0, 255],
        ),
    )
    build_menu.add_building(
        Building("textures/teamushroomvat1.png", 12, 2, Vector2Int(4, 3)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            "Price: 2\nHealth: 12",
            Vector2(95, 50),
            20,
            1,
            text_color=[0, 0, 0, 255],
        ),
    )
    build_menu.add_building(
        Building("textures/turbine1.png", 50, 8, Vector2Int(3, 4)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            "Price: 8\nHealth: 50",
            Vector2(95, 50),
            20,
            1,
            text_color=[0, 0, 0, 255],
        ),
    )
    build_menu.add_building(
        SmallBomb("textures/concretemixer1.png", 0, 2, Vector2Int(1, 1)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            "Price: 2\nPower: 1\nRadius: 3",
            Vector2(90, 70),
            20,
            1,
            text_color=[0, 0, 0, 255],
        ),
    )
    build_menu.add_building(
        Bomb("textures/concretemixer1.png", 0, 8, Vector2Int(1, 1)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            "Price: 8\nPower: 3\nRadius: 5",
            Vector2(90, 70),
            20,
            1,
            text_color=[0, 0, 0, 255],
        ),
    )
    build_menu.add_building(
        LargeBomb("textures/concretemixer1.png", 0, 25, Vector2Int(1, 1)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            "Price: 25\nPower: 10\nRadius: 7",
            Vector2(90, 70),
            20,
            1,
            text_color=[0, 0, 0, 255],
        ),
    )
    g_field.scene1.objects.add(MainBuilding(Vector2(30 * 16, 30 * 16)))
    g_field.scene1.uiobjects.add(build_menu, False)
    get.request("new", scene = g_field.scene1)
    while not pyray.window_should_close():
        if fpsmanager.tick():
            mushroomsmanager.update()
            manager.current_scene.update()
            pyray.begin_drawing()
            pyray.clear_background((0, 0, 0, 255))
            manager.current_scene.draw()
            pyray.end_drawing()


if __name__ == "__main__":
    get_coefficient.request("start")
    get.request("start")
    try:
        main()
    finally:
        get_coefficient.request("stop")
        get.request("stop")
