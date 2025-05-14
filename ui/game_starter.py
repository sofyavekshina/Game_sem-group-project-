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
        Запускает демонстрационную сцену игры.
        
        Returns:
            bool: True если игра запущена успешно, False в противном случае.
        """
        try:
            # Переходим в каталог с игрой для корректного импорта
            current_dir = os.getcwd()
            sys.path.insert(0, current_dir)
            
            # Создаем свой вариант демо-сцены на основе demomain.py
            # Это обходит проблемы с импортами
            print(f"Запуск демо-сцены с данными: {self.save_data}")
            
            # Импортируем необходимые модули
            from baselogic.colliders import Collider
            from baselogic.math import Vector2, Vector2Int
            from baselogic.objects import Camera, RectObject
            from baselogic.render import PyrayRenderRect
            from baselogic.scene import Scene, SceneManager
            from baselogic.utils import CameraMover
            from baselogic.fps import FPSmanager
            from field.field import Field
            
            import random
            import pyray
            
            # Создаем класс Selectable из demomain.py
            class Selectable(RectObject):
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
                    if self.check_tag("selected"):
                        self.color[3] = 255
                    else:
                        self.color[3] = 80
            
            # Основная логика из demomain.main()
            x = 63
            y = 63

            # Используем существующее окно вместо создания нового
            window_size = Vector2(self.screen_width, self.screen_height)

            manager = SceneManager()
            fpsmanager = FPSmanager()
            fpsmanager.set_fps(60)
            fpsmanager.rare_event_frames = 5

            scene1 = Scene(name="scene1", camera=Camera(size=window_size))

            scene1.objects.add(Field(field_size=Vector2Int(x, y)))
            
            # Передача имени игрока из save_data, если оно есть
            player_name = self.save_data.get('player_name', 'Unknown Player')
            print(f"Демо-сцена запущена с именем игрока: {player_name}")
            
            # Создаем юнитов на поле
            for _ in range((x + y) // 2 + 1):
                scene1.objects.add(
                    Selectable(
                        name="rect",
                        position=Vector2(
                            random.randint(0, x - 1) * 16 + 1, random.randint(0, y - 1) * 16 + 1
                        ),
                        size=Vector2(15, 15),
                        color=[233, 67, 105, 255],
                    )
                )
            scene1.objects.add(
                CameraMover(max_scale=4, min_scale=1.5, max_bound=Vector2(16 * x, 16 * y))
            )
            manager.add_scene(scene1)
            manager.change_scene("scene1")
            
            # Вместо создания нового игрового цикла, возвращаем сцену и менеджеры
            # для интеграции в существующий игровой цикл UI
            from ui_manager import MenuState
            
            # Сохраняем данные для доступа из UI-менеджера
            self.demo_scene_manager = manager
            self.demo_fpsmanager = fpsmanager
            self.player_name = player_name
            
            # Сообщаем UI-менеджеру, что мы готовы перейти в игровой режим
            print(f"Игра готова с именем игрока: {player_name}")
            
            return True
        except Exception as e:
            print(f"Ошибка при запуске демо-сцены: {e}")
            import traceback
            traceback.print_exc()
            return False