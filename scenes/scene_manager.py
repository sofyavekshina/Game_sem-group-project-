from typing import Dict, Optional, Type, Any
import pyray
import os

class Scene:
    """
    Базовый класс для всех игровых сцен.
    """
    def __init__(self, scene_manager):
        """
        Инициализирует сцену со ссылкой на менеджер сцен.
        
        :param scene_manager: Менеджер сцен, который управляет этой сценой
        """
        self.scene_manager = scene_manager
        
    def initialize(self):
        """
        Вызывается при первой загрузке сцены. Переопределяется в производных классах.
        """
        pass
        
    def update(self, delta_time: float):
        """
        Обновляет логику сцены. Вызывается один раз за кадр.
        
        :param delta_time: Время, прошедшее с последнего кадра в секундах
        """
        pass
        
    def draw(self):
        """
        Отрисовывает сцену. Вызывается один раз за кадр после обновления.
        """
        pass
        
    def handle_input(self):
        """
        Обрабатывает ввод для сцены. Вызывается перед обновлением.
        """
        pass
        
    def cleanup(self):
        """
        Очищает ресурсы перед удалением сцены. Переопределяется в производных классах.
        """
        pass


class SceneManager:
    """
    Управляет игровыми сценами, обрабатывает переходы между сценами и обновления.
    """
    def __init__(self):
        """
        Инициализирует менеджер сцен.
        """
        self.scenes: Dict[str, Type[Scene]] = {}
        self.active_scene: Optional[Scene] = None
        self.active_scene_name: Optional[str] = None
        self.screen_width = 800
        self.screen_height = 600
        self.custom_font = None
        
    def initialize(self, screen_width: int, screen_height: int):
        """
        Инициализирует менеджер сцен с размерами экрана и загружает шрифт.
        
        :param screen_width: Ширина игрового окна
        :param screen_height: Высота игрового окна
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # Загрузка пользовательского шрифта
        font_path = os.path.join("assets", "Font Over.otf")
        if os.path.exists(font_path):
            self.custom_font = pyray.load_font(font_path)
        else:
            print(f"Предупреждение: Шрифт '{font_path}' не найден. Используется шрифт по умолчанию.")
        
    def register_scene(self, scene_name: str, scene_class: Type[Scene]):
        """
        Регистрирует сцену в менеджере.
        
        :param scene_name: Имя, используемое для ссылки на сцену
        :param scene_class: Класс сцены для регистрации
        """
        self.scenes[scene_name] = scene_class
        
    def set_active_scene(self, scene_name: str):
        """
        Изменяет текущую активную сцену.
        
        :param scene_name: Имя сцены для активации
        """
        if scene_name not in self.scenes:
            raise ValueError(f"Scene '{scene_name}' is not registered.")
            
        if self.active_scene:
            self.active_scene.cleanup()
            
        self.active_scene = self.scenes[scene_name](self)
        self.active_scene_name = scene_name
        self.active_scene.initialize()
        
    def update(self, delta_time: float):
        """
        Обновляет активную сцену.
        
        :param delta_time: Время, прошедшее с последнего кадра в секундах
        """
        if self.active_scene:
            self.active_scene.handle_input()
            self.active_scene.update(delta_time)
            
    def draw(self):
        """
        Отрисовывает активную сцену.
        """
        if self.active_scene:
            self.active_scene.draw()
            
    def get_screen_dimensions(self) -> tuple:
        """
        Получает размеры игрового окна.
        
        :return: Кортеж (ширина, высота)
        """
        return (self.screen_width, self.screen_height)
        
    def get_font(self):
        """
        Получает загруженный пользовательский шрифт или None, если шрифт не загружен.
        
        :return: Загруженный шрифт или None
        """
        return self.custom_font
