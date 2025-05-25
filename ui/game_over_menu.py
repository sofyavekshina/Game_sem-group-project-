import pyray as pr
import random
import math
from ui.abstract_ui import UIContainer
from ui.buttons import Button
from ui.particle_system import ParticleSystem
from baselogic.math import Vector2
from baselogic.scene import Scene, GameObjectList

class GameOverMenu(UIContainer):
    """
    Меню окончания игры (поражение или победа) с анимированными эффектами.
    """
    
    def __init__(self, screen_width: int, screen_height: int, is_victory: bool = False, 
                 back_to_menu_callback=None, restart_game_callback=None):
        """
        Инициализирует меню окончания игры.
        
        Args:
            screen_width (int): Ширина экрана.
            screen_height (int): Высота экрана.
            is_victory (bool): True для победы, False для поражения.
            back_to_menu_callback (callable): Функция для возврата в главное меню.
            restart_game_callback (callable): Функция для перезапуска игры.
        """
        super().__init__()
        
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.is_victory = is_victory
        self.back_to_menu_callback = back_to_menu_callback
        self.restart_game_callback = restart_game_callback
        
        # Устанавливаем размер контейнера
        self.width = screen_width
        self.height = screen_height
        self.x = 0
        self.y = 0
        
        # Создаем сцену для UI объектов
        self.scene = Scene(name="game_over_scene")
        
        # Настройки в зависимости от результата игры
        if is_victory:
            self.title_text = "VICTORY!"
            self.subtitle_text = "Congratulations! You have successfully sent an SOS-signal!"
            self.title_color = (50, 255, 50, 255)  # Зеленый
            self.bg_color = (0, 50, 0, 100)  # Темно-зеленый полупрозрачный
            self.particle_colors = [
                (255, 255, 0, 220),   # Золотой
                (255, 215, 0, 200),   # Желтый
                (255, 140, 0, 180),   # Оранжевый
                (50, 255, 50, 190),   # Зеленый
            ]
        else:
            self.title_text = "DEFEAT"
            self.subtitle_text = "You were eaten..."
            self.title_color = (255, 50, 50, 255)  # Красный
            self.bg_color = (50, 0, 0, 100)  # Темно-красный полупрозрачный
            self.particle_colors = [
                (255, 100, 100, 220), # Красный
                (255, 150, 0, 200),   # Оранжевый
                (100, 100, 100, 180), # Серый
                (150, 50, 50, 190),   # Темно-красный
            ]
        
        # Настройки заголовка
        title_font_size = 60
        title_width = pr.measure_text(self.title_text, title_font_size)
        title_x = (screen_width - title_width) // 2
        title_y = screen_height // 4
        
        self.title = {
            "text": self.title_text,
            "x": title_x,
            "y": title_y,
            "font_size": title_font_size,
            "color": self.title_color,
            "animation_time": 0,
            "pulse_intensity": 1.0
        }
        
        # Настройки подзаголовка
        subtitle_font_size = 24
        subtitle_width = pr.measure_text(self.subtitle_text, subtitle_font_size)
        subtitle_x = (screen_width - subtitle_width) // 2
        subtitle_y = title_y + 80
        
        self.subtitle = {
            "text": self.subtitle_text,
            "x": subtitle_x,
            "y": subtitle_y,
            "font_size": subtitle_font_size,
            "color": (200, 200, 200, 255),
            "animation_time": 0
        }
        
        # Создаем системы частиц для эффекта
        self.particle_systems = []
        for i in range(5):
            x_pos = random.randint(100, screen_width - 100)
            y_pos = random.randint(100, screen_height - 100)
            
            particle_system = ParticleSystem(
                Vector2(x_pos, y_pos),
                self.particle_colors,
                1.5,  # Частота
                3.0,  # Время жизни
                min_speed=20.0,
                max_speed=50.0,
                direction=Vector2(0, -1) if is_victory else Vector2(0, 1),
                spread_angle=45
            )
            self.particle_systems.append(particle_system)
        
        # Создаем кнопки
        button_width = 300
        button_height = 50
        button_x = (screen_width - button_width) // 2
        button_start_y = screen_height // 2 + 100
        button_spacing = 70
        button_font_size = 24
        
        # Кнопка "В главное меню"
        menu_button = Button(
            button_x, button_start_y, 
            button_width, button_height, 
            "Main Menu", button_font_size, 
            self.back_to_menu_callback
        )
        
        # Кнопка "Играть снова"
        restart_button = Button(
            button_x, button_start_y + button_spacing, 
            button_width, button_height, 
            "Again", button_font_size, 
            self.restart_game_callback
        )
        
        # Добавляем кнопки
        self._add_button_with_gameobject(menu_button, "menu_button", 10)
        self._add_button_with_gameobject(restart_button, "restart_button", 20)
        
        # Фоновые звезды/искры
        self.background_effects = []
        for _ in range(30):
            self.background_effects.append({
                "x": random.randint(0, screen_width),
                "y": random.randint(0, screen_height),
                "size": random.uniform(1, 4),
                "speed": random.uniform(5, 15),
                "brightness": random.uniform(0.3, 1.0),
                "color": random.choice(self.particle_colors)
            })
        
        # Анимация
        self.animation_time = 0
    
    def _add_button_with_gameobject(self, button, name, z_index):
        """
        Добавляет кнопку как в стандартный список элементов, так и в GameObjectList сцены.
        """
        self.add_element(button)
        
        try:
            button_obj = button.to_game_object(z_index=z_index, name=name, create_collider=True)
            self.scene.uiobjects.add(button_obj, do_copy=False)
            button_obj.add_tag("button")
            button_obj.__dict__['ui_element'] = button
        except Exception as e:
            print(f"Ошибка при добавлении кнопки {name} в сцену: {e}")
    
    def update(self, mouse_pos: Vector2):
        """
        Обновляет состояние меню.
        """
        delta_time = pr.get_frame_time()
        self.animation_time += delta_time
        
        # Обновляем анимацию заголовка
        self.title["animation_time"] += delta_time
        pulse = 1.0 + 0.2 * math.sin(self.animation_time * 2.0)
        self.title["pulse_intensity"] = pulse
        
        # Обновляем анимацию подзаголовка
        self.subtitle["animation_time"] += delta_time
        
        # Обновляем системы частиц
        for particle_system in self.particle_systems:
            particle_system.update(delta_time)
        
        # Обновляем фоновые эффекты
        for effect in self.background_effects:
            if self.is_victory:
                effect["y"] -= effect["speed"] * delta_time
                if effect["y"] < -10:
                    effect["y"] = self.screen_height + 10
                    effect["x"] = random.randint(0, self.screen_width)
            else:
                effect["y"] += effect["speed"] * delta_time
                if effect["y"] > self.screen_height + 10:
                    effect["y"] = -10
                    effect["x"] = random.randint(0, self.screen_width)
        
        # Обновляем кнопки
        for element in self.elements:
            if hasattr(element, 'update'):
                element.update(mouse_pos)
    
    def on_click(self, pos: Vector2) -> bool:
        """
        Обрабатывает клики по элементам меню.
        """
        # Проверяем клики по кнопкам
        for element in self.elements:
            if hasattr(element, 'on_click') and element.on_click(pos):
                return True
        
        return False
    
    def draw(self):
        """
        Отрисовывает меню окончания игры.
        """
        # Рисуем полупрозрачный фон
        pr.draw_rectangle(0, 0, self.screen_width, self.screen_height, self.bg_color)
        
        # Рисуем фоновые эффекты
        for effect in self.background_effects:
            color = (*effect["color"][:3], int(effect["brightness"] * effect["color"][3]))
            pr.draw_circle(int(effect["x"]), int(effect["y"]), effect["size"], color)
        
        # Рисуем системы частиц
        for particle_system in self.particle_systems:
            particle_system.draw()
        
        # Рисуем заголовок с пульсацией
        title_color = self.title["color"]
        pulse = self.title["pulse_intensity"]
        pulsed_color = (
            min(255, int(title_color[0] * pulse)),
            min(255, int(title_color[1] * pulse)),
            min(255, int(title_color[2] * pulse)),
            title_color[3]
        )
        
        pr.draw_text(
            self.title["text"],
            self.title["x"],
            self.title["y"],
            self.title["font_size"],
            pulsed_color
        )
        
        # Рисуем подзаголовок
        pr.draw_text(
            self.subtitle["text"],
            self.subtitle["x"],
            self.subtitle["y"],
            self.subtitle["font_size"],
            self.subtitle["color"]
        )
        
        # Рисуем кнопки
        for element in self.elements:
            if hasattr(element, 'draw'):
                element.draw()