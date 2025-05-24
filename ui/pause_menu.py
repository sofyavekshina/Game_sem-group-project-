"""
Модуль с классом меню паузы.
"""
import pyray as pr
import math
import random
from baselogic.math import Vector2
from ui.abstract_ui import UIContainer
from ui.buttons import Button

class PauseMenu(UIContainer):
    """
    Меню паузы, отображаемое во время игры.
    """
    
    def __init__(self, screen_width: int, screen_height: int, resume_callback=None, main_menu_callback=None, save_game_callback=None):
        """
        Инициализирует меню паузы.
        
        Args:
            screen_width (int): Ширина экрана.
            screen_height (int): Высота экрана.
            resume_callback (callable): Функция для возобновления игры.
            main_menu_callback (callable): Функция для возврата в главное меню.
            save_game_callback (callable): Функция для сохранения игры.
        """
        super().__init__()
        
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.resume_callback = resume_callback
        self.main_menu_callback = main_menu_callback
        self.save_game_callback = save_game_callback
        
        # Установка размеров
        self.width = screen_width
        self.height = screen_height
        self.x = 0
        self.y = 0
        
        # Настройка UI
        self._setup_ui(screen_width, screen_height)
        
        # Начальное время для анимаций
        self.animation_time = 0
        
        # Эффект пульсации для заголовка
        self.title_glow = 0
        self.title_pulse_speed = 1.2
        
        # Создаем полупрозрачный фон
        self.bg_alpha = 180  # 0-255, где 0 - полностью прозрачный
        
        # Добавляем частицы для эффекта
        self.particles = []
        for _ in range(30):
            self.particles.append({
                "x": random.randint(0, screen_width),
                "y": random.randint(0, screen_height),
                "size": random.uniform(1, 3),
                "speed": random.uniform(5, 15),
                "color": (
                    random.randint(180, 255),
                    random.randint(180, 255),
                    random.randint(200, 255),
                    random.randint(50, 150)
                )
            })
    
    def _setup_ui(self, screen_width: int, screen_height: int):
        """
        Настраивает элементы пользовательского интерфейса.
        
        Args:
            screen_width (int): Ширина экрана.
            screen_height (int): Высота экрана.
        """
        # Размеры кнопок
        button_width = 250
        button_height = 60
        button_padding = 20
        button_font_size = 24
        
        # Добавляем третью кнопку для сохранения
        num_buttons = 3 if self.save_game_callback else 2
        
        # Вертикальное центрирование кнопок
        center_y = screen_height // 2
        total_height = button_height * num_buttons + button_padding * (num_buttons - 1)
        start_y = center_y - total_height // 2
        
        # Центрирование по горизонтали
        button_x = screen_width // 2 - button_width // 2
        
        # Кнопка "Продолжить"
        resume_button = Button(
            button_x,
            start_y,
            button_width, button_height,
            "Продолжить", button_font_size,
            self.resume_callback,
            background_color=(40, 100, 80, 220),  # Зеленоватый оттенок
            hover_color=(60, 160, 120, 240),  # Немного ярче при наведении
            text_color=(220, 220, 220, 255)  # Светлый текст
        )
        
        # Кнопка "Сохранить игру", если есть callback
        if self.save_game_callback:
            save_button = Button(
                button_x,
                start_y + button_height + button_padding,
                button_width, button_height,
                "Сохранить игру", button_font_size,
                self.save_game_callback,
                background_color=(40, 60, 120, 220),  # Синеватый оттенок
                hover_color=(60, 100, 200, 240),  # Немного ярче при наведении
                text_color=(220, 220, 220, 255)  # Светлый текст
            )
            self.add_element(save_button)
        
        # Кнопка "Вернуться в главное меню"
        main_menu_button = Button(
            button_x,
            start_y + (button_height + button_padding) * (num_buttons - 1),
            button_width, button_height,
            "В главное меню", button_font_size,
            self.main_menu_callback,
            background_color=(80, 40, 40, 220),  # Красноватый оттенок
            hover_color=(160, 60, 60, 240),  # Немного ярче при наведении
            text_color=(220, 220, 220, 255)  # Светлый текст
        )
        
        # Добавляем кнопки в контейнер
        self.add_element(resume_button)
        self.add_element(main_menu_button)
    
    def update(self, mouse_pos=None):
        """
        Обновляет состояние меню.
        
        Args:
            mouse_pos (Vector2, optional): Текущая позиция мыши.
        """
        delta_time = pr.get_frame_time()
        self.animation_time += delta_time
        
        # Обновляем эффект пульсации для заголовка
        self.title_glow = 0.5 + 0.5 * math.sin(self.animation_time * self.title_pulse_speed)
        
        # Обновляем частицы фона
        for particle in self.particles:
            particle["y"] += particle["speed"] * delta_time
            if particle["y"] > self.screen_height:
                particle["y"] = 0
                particle["x"] = random.randint(0, self.screen_width)
    
    def on_click(self, pos: Vector2) -> bool:
        """
        Обрабатывает клик для всех UI элементов в меню.
        
        Args:
            pos (Vector2): Позиция клика.
            
        Returns:
            bool: True если клик был обработан, False в противном случае.
        """
        for element in self.elements:
            if hasattr(element, 'on_click') and element.on_click(pos):
                return True
        return False
    
    def draw(self, *args, **kwargs):
        """
        Отрисовывает меню паузы.
        
        Args:
            *args: Переменное количество аргументов.
            **kwargs: Переменное количество именованных аргументов.
        """
        # Рисуем полупрозрачный фон поверх игры
        pr.draw_rectangle(0, 0, self.screen_width, self.screen_height, 
                        (0, 0, 20, self.bg_alpha))
        
        # Рисуем частицы на фоне для эффекта
        for particle in self.particles:
            pr.draw_circle(
                int(particle["x"]), 
                int(particle["y"]), 
                particle["size"],
                particle["color"]
            )
        
        # Рисуем заголовок с эффектом свечения
        title_text = "ПАУЗА"
        title_font_size = 60
        title_width = pr.measure_text(title_text, title_font_size)
        title_x = self.screen_width // 2 - title_width // 2
        title_y = self.screen_height // 3
        
        # Эффект свечения для заголовка
        glow_intensity = int(180 * self.title_glow)
        r = min(255, 180 + glow_intensity // 3)
        g = min(255, 180 + glow_intensity // 3)
        b = min(255, 220 + glow_intensity // 2)
        glow_color = (r, g, b, 255)
        
        # Рисуем заголовок
        pr.draw_text(title_text, title_x, title_y, title_font_size, glow_color)
        
        # Рисуем все элементы UI
        for element in self.elements:
            if hasattr(element, 'draw') and callable(element.draw):
                element.draw(*args, **kwargs)