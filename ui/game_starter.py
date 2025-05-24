"""
Модуль для запуска игры и перехода от меню к игровому процессу.
"""
import sys
import os
import importlib
import pyray as pr
from ui.transitions import FadeTransition

class GameStarter:
    """
    Класс для запуска игры из меню и управления переходом.
    """
    
    def __init__(self, screen_width: int, screen_height: int):
        """
        Инициализирует запускатель игры.
        
        Args:
            screen_width (int): Ширина экрана.
            screen_height (int): Высота экрана.
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # Эффект перехода между меню и игрой
        self.transition = FadeTransition(1.0)  # Более плавный переход (1 секунда)
        self.transitioning = False
        self.transition_complete = False
        
        # Данные сохранения для передачи в игру
        self.save_data = None
        
        # Хранение компонентов игры
        self.game_components = None
    
    def start_game(self, save_data):
        """
        Запускает игру с указанными данными сохранения.
        
        Args:
            save_data (dict): Данные сохранения для передачи в игру.
        """
        self.save_data = save_data
        self.transitioning = True
        self.transition_complete = False
        self.transition.start(True)
        
        print(f"Запуск игры с сохранением: {save_data.get('player_name', 'Нет имени')}")
    
    def update(self):
        """
        Обновляет состояние перехода.
        
        Returns:
            bool: True, если переход завершен и можно запускать игру, False в противном случае.
        """
        if not self.transitioning:
            return False
            
        delta_time = pr.get_frame_time()
        self.transition.update(delta_time)
        
        # Когда переход завершен
        if not self.transition.active and not self.transition_complete:
            self.transition_complete = True
            return True
            
        return False
    
    def draw(self):
        """
        Отрисовывает эффект перехода.
        """
        if self.transitioning:
            self.transition.draw(self.screen_width, self.screen_height)
    
    def launch_demo_scene(self):
        """
        Запускает демонстрационную сцену игры в текущем окне.
        
        Returns:
            bool: True если игра запущена успешно, False в противном случае.
        """
        try:
            # Импортируем модуль, но не вызываем его main() напрямую
            import demo_buildings
            from demo_buildings import SceneManager, CameraMover, CoinCounter, SellBuilding, BuildMenu
            import g_field
            from baselogic.math import Vector2, Vector2Int
            from buildings.buildings import Building, MainBuilding
            from buildings.build_menu import BuildButtonText
            from nonabstract.bomb import Bomb, LargeBomb, SmallBomb
            from mushrooms.population_manager import MushroomPopulationManager
            from mushrooms import get_coefficient
            from moving import get
            from field.field import Field
            from baselogic.fps import FPSmanager
            
            print(f"Запуск демо-сцены с данными: {self.save_data}")
            
            # Используем существующие размеры окна вместо создания нового
            window_size = Vector2(self.screen_width, self.screen_height)
            
            # Инициализируем менеджеры и FPS
            manager = SceneManager()
            fpsmanager = FPSmanager()
            fpsmanager.set_fps(30)
            fpsmanager.rare_event_frames = 5
            
            # Инициализируем системы
            get_coefficient.request("start")
            get.request("start")
            
            # Настраиваем поле
            x = 63
            y = 63
            
            # Создаем сцену и менеджер грибов
            mushroomsmanager = MushroomPopulationManager(g_field.scene1)
            g_field.scene1.objects.add(Field(field_size=Vector2Int(x, y)))
            g_field.scene1.objects.add(
                CameraMover(max_scale=4, min_scale=1.5, max_bound=Vector2(16 * x, 16 * y))
            )
            g_field.scene1.uiobjects.add(CoinCounter(position=Vector2(window_size.x - 350, 15)))

            # Создаем кнопки продажи зданий
            sell_button = SellBuilding(
                Vector2(window_size.x - 60, window_size.y - 60),
                Vector2(50, 50),
                [230, 100, 100, 255],
            )
            sell_button.text.position -= Vector2(14, 9)
            g_field.scene1.uiobjects.add(sell_button, False)

            # Создаем меню строительства
            build_menu = BuildMenu(button_size=70, border_size=5)
            build_menu.position = Vector2(10, window_size.y - 10 - build_menu.size.y)

            manager.add_scene(g_field.scene1)
            manager.change_scene("scene1")

            # Добавляем здания в меню строительства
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
            
            # Возвращаем сцену и менеджеры для использования в UI
            return {
                'scene_manager': manager,
                'fps_manager': fpsmanager,
                'mushrooms_manager': mushroomsmanager,
                'current_scene': g_field.scene1
            }
            
        except Exception as e:
            print(f"Ошибка при запуске demo_buildings: {e}")
            import traceback
            traceback.print_exc()
            return False
