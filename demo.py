"""Файл с демонстрацией работы зданий"""

import pyray

from baselogic.math import Vector2, Vector2Int
from baselogic.scene import Scene, SceneManager
from baselogic.utils import CameraMover
from baselogic.fps import FPSmanager
from field.field import Field
from coins.coins import CoinCounter
from buildings.buildings import Building, MainBuilding
from buildings.build_menu import BuildButtonText, BuildMenu, SellBuilding
from nonabstract.bomb import Bomb, LargeBomb, SmallBomb
from mushrooms.population_manager import MushroomPopulationManager
from mushrooms import get_coefficient
from moving import get
import g_field
from process.process import GameTimer


def create_game_scene(scene: Scene, window_size: Vector2) -> None:
    """Создать объекты для сцены игры

    :param scene: Сцена игры
    :type scene: Scene
    :param window_size: Размеры окна
    :type window_size: Vector2
    """

    x, y = 63, 63

    scene.objects.add(Field(field_size=Vector2Int(x, y)))
    scene.objects.add(
        CameraMover(max_scale=4, min_scale=1.5, max_bound=Vector2(16 * x, 16 * y))
    )
    scene.objects.add(MainBuilding(Vector2(30 * 16, 30 * 16)))
    scene.uiobjects.add(CoinCounter(position=Vector2(window_size.x - 350, 15), time=30))
    scene.uiobjects.add(GameTimer())

    sell_button = SellBuilding(
        Vector2(window_size.x - 60, window_size.y - 60),
        Vector2(50, 50),
        [230, 100, 100, 255],
    )
    sell_button.text.position -= Vector2(14, 9)
    scene.uiobjects.add(sell_button, False)

    build_menu = BuildMenu(button_size=70, border_size=5)
    build_menu.position = Vector2(10, window_size.y - 10 - build_menu.size.y)

    scene.uiobjects.add(build_menu, False)


def create_build_menu(build_menu: BuildMenu) -> None:
    """Создать объекты для меню построек

    :param build_menu: Меню построек
    :type build_menu: BuildMenu
    """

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
        SmallBomb("textures/concretemixer1.png", 1, 1, Vector2Int(1, 1)),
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
        Bomb("textures/concretemixer1.png", 1, 3, Vector2Int(1, 1)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            "Price: 5\nPower: 3\nRadius: 5",
            Vector2(90, 70),
            20,
            1,
            text_color=[0, 0, 0, 255],
        ),
    )
    build_menu.add_building(
        LargeBomb("textures/concretemixer1.png", 1, 8, Vector2Int(1, 1)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            "Price: 8\nPower: 10\nRadius: 7",
            Vector2(90, 70),
            20,
            1,
            text_color=[0, 0, 0, 255],
        ),
    )


def main() -> None:
    """Главная функция, в которой создаются сущности сцен, игровых объектов и объектов интерфейса"""

    window_size = Vector2(800, 600)

    pyray.set_trace_log_level(4)
    pyray.init_window(int(window_size.x), int(window_size.y), "game")

    manager = SceneManager()
    fpsmanager = FPSmanager()
    fpsmanager.set_fps(30)
    fpsmanager.rare_event_frames = 5
    mushroomsmanager = MushroomPopulationManager(g_field.scene1)

    create_game_scene(g_field.scene1, window_size)

    SceneManager().add_scene(g_field.scene1)
    SceneManager().change_scene("scene1")

    create_build_menu(g_field.scene1.uiobjects.get_first_by_name("build menu"))

    get.request("new", scene=g_field.scene1)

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
