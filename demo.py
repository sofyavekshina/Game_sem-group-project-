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
from nonabstract.bomb import Bomb
from mushrooms.population_manager import MushroomPopulationManager
from mushrooms import get_coefficient
from moving import get
import g_field
from process.process import GameTimer


def create_game_scene(scene: Scene, window_size: Vector2, save_data=None) -> None:
    """Создать объекты для сцены игры

    :param scene: Сцена игры
    :type scene: Scene
    :param window_size: Размеры окна
    :type window_size: Vector2
    :param save_data: Данные сохранения (опционально)
    :type save_data: dict
    """

    x, y = 30, 30

    scene.objects.add(Field(field_size=Vector2Int(x, y)))
    scene.objects.add(
        CameraMover(max_scale=8, min_scale=2, max_bound=Vector2(16 * x, 16 * y))
    )
    scene.objects.add(MainBuilding(Vector2(x * 16 / 2, y * 16 / 2)))
    
    # Создаем счетчик монет с учетом данных из сохранения
    if save_data and 'coins_amount' in save_data:
        # Если есть сохраненное состояние счетчика монет
        coins_position = Vector2(
            save_data.get('coins_position', {}).get('x', window_size.x - 350),
            save_data.get('coins_position', {}).get('y', 15)
        )
        coins_amount = save_data.get('coins_amount', 20)
        coins_time = save_data.get('coins_time', 30)
        if isinstance(coins_time, int) and coins_time > 0:
            # Преобразуем время из фреймов в секунды
            coins_time = coins_time / FPSmanager().get_fps() if FPSmanager().get_fps() > 0 else 30
        
        coins_per_time_fix = save_data.get('coins_per_time_fix', 30)
        coins_per_time_mult = save_data.get('coins_per_time_mult', 5)
        
        # Создаем счетчик монет с сохраненными параметрами
        coin_counter = CoinCounter(
            init_coins=coins_amount,
            position=coins_position,
            time=coins_time,
            coins_per_time_fix=coins_per_time_fix,
            coins_per_time_mult=coins_per_time_mult
        )
        
        scene.uiobjects.add(coin_counter)
        print(f"Создан счетчик монет из сохранения: монеты={coins_amount}, позиция={coins_position}")
    else:
        # Создаем стандартный счетчик монет
        scene.uiobjects.add(
            CoinCounter(
                position=Vector2(window_size.x - 350, 15),
                time=30,
                coins_per_time_fix=30,
                coins_per_time_mult=5,
            )
        )
    
    # Создаем таймер с учетом данных из сохранения
    if save_data and 'timer_time' in save_data:
        # Если есть сохраненное состояние таймера
        timer_position = Vector2(
            save_data.get('timer_position', {}).get('x', 0),
            save_data.get('timer_position', {}).get('y', 0)
        )
        
        # Используем точное сохраненное значение таймера, если оно есть
        if 'timer_exact_time' in save_data:
            timer_time = int(save_data.get('timer_exact_time'))
        else:
            timer_time = int(save_data.get('timer_time', 600))
            
        # Печатаем значение для отладки
        print(f"Загружаем таймер со значением: {timer_time} секунд")
        
        timer_format = save_data.get('timer_format', "Time left: {minutes}:{seconds}")
        
        # Создаем таймер с сохраненными параметрами
        timer = GameTimer(
            time=timer_time,
            position=timer_position,
            text_format=timer_format
        )
        
        # Устанавливаем позицию текста, если она сохранена
        if 'timer_text_position' in save_data:
            timer.text.position = Vector2(
                save_data['timer_text_position'].get('x', 10),
                save_data['timer_text_position'].get('y', 15)
            )
        
        scene.uiobjects.add(timer)
        print(f"Создан таймер из сохранения: время={timer_time}, позиция={timer_position}")
    else:
        # Создаем стандартный таймер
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

    h1, p1 = 10, 2
    h2, p2 = 20, 4
    h3, p3 = 70, 16
    bp1, bbp1, bbr1 = 4, 5, 2
    bp2, bbp2, bbr2 = 8, 3, 10
    bp3, bbp3, bbr3 = 12, 8, 6

    build_menu.add_building(
        Building("textures/wall1.png", h1, p1, Vector2Int(1, 1)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            f"Price: {p1}\nHealth: {h1}",
            Vector2(95, 50),
            20,
            1,
            text_color=[0, 0, 0, 255],
        ),
    )
    build_menu.add_building(
        Building("textures/wall2.png", h2, p2, Vector2Int(1, 1)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            f"Price: {p2}\nHealth: {h2}",
            Vector2(95, 50),
            20,
            1,
            text_color=[0, 0, 0, 255],
        ),
    )
    build_menu.add_building(
        Building("textures/wall3.png", h3, p3, Vector2Int(1, 1)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            f"Price: {p3}\nHealth: {h3}",
            Vector2(95, 50),
            20,
            1,
            text_color=[0, 0, 0, 255],
        ),
    )

    build_menu.add_building(
        Bomb("textures/concretemixer1.png", bp1, bbp1, bbr1, Vector2Int(1, 1)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            f"Price: {bp1}\nPower: {bbp1}\nRadius: {bbr1}",
            Vector2(90, 70),
            20,
            1,
            text_color=[0, 0, 0, 255],
        ),
    )
    build_menu.add_building(
        Bomb("textures/concretemixer2.png", bp2, bbp2, bbr2, Vector2Int(1, 1)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            f"Price: {bp2}\nPower: {bbp2}\nRadius: {bbr2}",
            Vector2(95, 70),
            20,
            1,
            text_color=[0, 0, 0, 255],
        ),
    )
    build_menu.add_building(
        Bomb("textures/concretemixer3.png", bp3, bbp3, bbr3, Vector2Int(1, 1)),
        BuildButtonText(
            "assets/Roboto-Regular.ttf",
            f"Price: {bp3}\nPower: {bbp3}\nRadius: {bbr3}",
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
    fpsmanager.rare_event_frames = 1
    mushroomsmanager = MushroomPopulationManager(100, g_field.scene1)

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
