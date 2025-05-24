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
        
        # Флаг для указания, что сцена уже загружена
        self.scene_loaded = False
        
        # Предзагруженная сцена (для загрузки сохранений)
        self.loaded_scene = None
    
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
    
    def start_game_with_loaded_scene(self, save_data, loaded_scene, skip_transition=False):
        """
        Запускает игру с предварительно загруженной сценой из сохранения.
        
        Args:
            save_data (dict): Данные сохранения.
            loaded_scene: Загруженная сцена.
            skip_transition (bool): Если True, не запускать анимацию перехода (используется когда переход управляется UIManager).
            
        Returns:
            bool: True если инициализация прошла успешно.
        """
        self.save_data = save_data
        self.loaded_scene = loaded_scene
        self.scene_loaded = True
        
        # Запускаем переход только если он не должен быть пропущен
        if not skip_transition:
            self.transitioning = True
            self.transition_complete = False
            self.transition.start(True)
        else:
            # Если переход пропускается, сразу устанавливаем флаг завершения
            self.transitioning = False
            self.transition_complete = True
            print("Переход в GameStarter пропущен, используется переход из UIManager")
        
        print(f"Игра инициализирована с загруженной сценой: {save_data.get('name', 'Без имени')}")
        return True
    
    def launch_demo_scene(self):
        """
        Запускает демонстрационную сцену игры в текущем окне.
        
        Returns:
            bool: True если игра запущена успешно, False в противном случае.
        """
        try:
            # Если у нас уже есть загруженная сцена, используем её вместо создания новой
            if self.scene_loaded and self.loaded_scene:
                import demo
                from demo import SceneManager, CameraMover
                from baselogic.fps import FPSmanager
                from mushrooms.population_manager import MushroomPopulationManager
                
                print(f"Использование предзагруженной сцены: {self.save_data.get('name', 'Без имени')}")
                
                # Инициализируем менеджеры и FPS
                manager = SceneManager()
                fpsmanager = FPSmanager()
                fpsmanager.set_fps(30)
                fpsmanager.rare_event_frames = 1
                
                # Добавляем загруженную сцену в менеджер
                manager.add_scene(self.loaded_scene)
                manager.change_scene(self.loaded_scene.name)
                
                # Создаем менеджер грибов с существующей сценой
                mushroomsmanager = MushroomPopulationManager(100, self.loaded_scene)
                
                # Возвращаем сцену и менеджеры для использования в UI
                return {
                    'scene_manager': manager,
                    'fps_manager': fpsmanager,
                    'mushrooms_manager': mushroomsmanager,
                    'current_scene': self.loaded_scene
                }
            
            # Стандартная инициализация новой игры
            # Импортируем модуль demo.py вместо demo_buildings
            import demo
            from demo import SceneManager, CameraMover, CoinCounter, SellBuilding, BuildMenu, create_game_scene, create_build_menu
            import g_field
            from baselogic.math import Vector2
            from mushrooms.population_manager import MushroomPopulationManager
            from mushrooms import get_coefficient
            from moving import get
            from baselogic.fps import FPSmanager
            
            print(f"Запуск демо-сцены из demo.py с данными: {self.save_data}")
            
            # Используем существующие размеры окна вместо создания нового
            window_size = Vector2(self.screen_width, self.screen_height)
            
            # Инициализируем менеджеры и FPS
            manager = SceneManager()
            fpsmanager = FPSmanager()
            fpsmanager.set_fps(30)
            fpsmanager.rare_event_frames = 1  # Как в demo.py
            
            # Инициализируем системы
            get_coefficient.request("start")
            get.request("start")
            
            # Создаем сцену и менеджер грибов с количеством 100 как в demo.py
            mushroomsmanager = MushroomPopulationManager(100, g_field.scene1)
            
            # Создаем игровую сцену с помощью функции из demo.py с учетом данных сохранения
            create_game_scene(g_field.scene1, window_size, self.save_data)
            
            # Добавляем сцену в менеджер и устанавливаем как текущую
            manager.add_scene(g_field.scene1)
            manager.change_scene("scene1")
            
            # Добавляем здания в меню строительства с помощью функции из demo.py
            create_build_menu(g_field.scene1.uiobjects.get_first_by_name("build menu"))
            
            # Инициализируем систему движения
            get.request("new", scene=g_field.scene1)
            
            # Возвращаем сцену и менеджеры для использования в UI
            return {
                'scene_manager': manager,
                'fps_manager': fpsmanager,
                'mushrooms_manager': mushroomsmanager,
                'current_scene': g_field.scene1
            }
            
        except Exception as e:
            print(f"Ошибка при запуске demo.py: {e}")
            import traceback
            traceback.print_exc()
            return False
