from scenes.scene_manager import Scene
import pyray
import random
from ui.ui import Button, Slider, UIParams, particle_system
from typing import List, Dict, Any
from baselogic.settings_system import SettingsSystem

class SettingsMenuScene(Scene):
    """
    Сцена меню настроек для игры StarMSHP.
    """
    def __init__(self, scene_manager):
        super().__init__(scene_manager)
        self.buttons = []
        self.sliders = []
        self.title_text = "Settings"
        self.title_font_size = 50
        self.settings_system = SettingsSystem()
        self.music_volume = self.settings_system.get_music_volume()
        self.sfx_volume = self.settings_system.get_sfx_volume()
        
    def initialize(self):
        """
        Инициализирует сцену меню настроек с ползунками и элементами интерфейса.
        """
        screen_width, screen_height = self.scene_manager.get_screen_dimensions()
        
        # Colors
        white_color = (255, 255, 255, 255)  # WHITE
        
        # UI dimensions
        control_width = 400
        control_height = 50
        control_x = (screen_width - control_width) // 2
        control_spacing = 30
        
        # Calculate vertical position for first control
        first_control_y = (screen_height - (3 * control_height + 2 * control_spacing)) // 2 + 50
        
        # Title text dimensions for positioning
        title_width = pyray.measure_text(self.title_text, self.title_font_size)
        title_x = (screen_width - title_width) // 2
        title_y = first_control_y - 100  # Position title above controls
        
        # Create sliders for volume controls
        # Music volume slider
        music_slider = Slider(
            UIParams(control_x, first_control_y, control_width, control_height),
            "Music",
            0.0,  # min_value
            1.0,  # max_value
            self.music_volume,  # current_value
            20,   # font_size
            white_color,
            lambda value: self.set_music_volume(value)
        )
        self.sliders.append(music_slider)
        
        # SFX volume slider
        sfx_y = first_control_y + control_height + control_spacing
        sfx_slider = Slider(
            UIParams(control_x, sfx_y, control_width, control_height),
            "Sound Effects",
            0.0,  # min_value
            1.0,  # max_value
            self.sfx_volume,  # current_value
            20,   # font_size
            white_color,
            lambda value: self.set_sfx_volume(value)
        )
        self.sliders.append(sfx_slider)
        
        # Back button
        back_y = sfx_y + control_height + control_spacing
        back_button = Button(
            UIParams(control_x + (control_width - 200) // 2, back_y, 200, control_height),
            "Back",
            20,
            white_color,
            white_color,
            2,
            lambda: self.scene_manager.set_active_scene("main_menu")
        )
        self.buttons.append(back_button)
        
        # Store title position
        self.title_x = title_x
        self.title_y = title_y
    
    def set_music_volume(self, volume: float) -> None:
        """
        Устанавливает громкость музыки и сохраняет настройку в файл.
        
        :param volume: Новое значение громкости (от 0.0 до 1.0)
        """
        self.music_volume = volume
        # Сохраняем настройку в файл
        self.settings_system.set_music_volume(volume)
        # Here you would also update the actual game audio
        # e.g., pyray.set_music_volume(self.music_volume)
    
    def set_sfx_volume(self, volume: float) -> None:
        """
        Устанавливает громкость звуковых эффектов и сохраняет настройку в файл.
        
        :param volume: Новое значение громкости (от 0.0 до 1.0)
        """
        self.sfx_volume = volume
        # Сохраняем настройку в файл
        self.settings_system.set_sfx_volume(volume)
        # Here you would also update the actual game audio
        # e.g., pyray.set_sound_volume(self.sfx_volume)
        
    def handle_input(self):
        """
        Обрабатывает пользовательский ввод для сцены меню настроек.
        """
        if pyray.is_mouse_button_pressed(pyray.MOUSE_BUTTON_LEFT):
            mouse_pos = pyray.get_mouse_position()
            
            # Check button clicks
            for button in self.buttons:
                button.handle_click((mouse_pos.x, mouse_pos.y))
            
            # Check slider clicks
            for slider in self.sliders:
                slider.handle_click((mouse_pos.x, mouse_pos.y))
    
    def update(self, delta_time: float):
        """
        Обновляет логику меню настроек, включая анимации и эффекты частиц.
        """
        # Update button animations
        for button in self.buttons:
            button.update(delta_time)
            
        # Update slider states
        for slider in self.sliders:
            slider.update(delta_time)
            
        # Обновляем систему частиц
        particle_system.update(delta_time)
        
        # Изредка создаем частицы около заголовка для декоративного эффекта
        # Увеличиваем количество частиц за счет вероятности генерации
        if random.random() < 0.05:  # 5% шанс за кадр (вместо 2% раньше)
            title_width = pyray.measure_text(self.title_text, self.title_font_size)
            # Создаем случайную позицию около заголовка
            rand_x = self.title_x + random.uniform(0, title_width)
            rand_y = self.title_y + random.uniform(-10, self.title_font_size + 10)
            
            # Создаем мерцающую частицу с увеличенной продолжительностью жизни
            particle_system.create_particles_burst(
                rand_x, rand_y,
                (255, 255, 255, 150),  # Полупрозрачный белый
                count=1,
                speed_min=5.0,
                speed_max=15.0,
                lifetime_min=1.0,  # Увеличиваем с 0.5 до 1.0
                lifetime_max=2.5,  # Увеличиваем с 1.2 до 2.5
                size_min=1.0,
                size_max=2.5   # Немного увеличиваем размер
            )
        
    def draw(self):
        """
        Отрисовывает сцену меню настроек и эффекты частиц.
        """
        pyray.clear_background((0, 0, 0, 255))  
        
        # Отрисовываем частицы в фоне (до остальных элементов)
        particle_system.draw()

        pyray.draw_text(
            self.title_text,
            self.title_x,
            self.title_y,
            self.title_font_size,
            (255, 255, 255, 255) 
        )
        
        for slider in self.sliders:
            slider.draw()
        
        for button in self.buttons:
            button.draw()
