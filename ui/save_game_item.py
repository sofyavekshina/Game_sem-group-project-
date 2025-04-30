import pyray as pr
import math
import random
from ui.abstract_ui import UI
from baselogic.math import Vector2
import os
from datetime import datetime

# Пробуем импортировать TextureManager для управления текстурами
try:
    from managers.textures import TextureManager
    use_texture_manager = True
except ImportError:
    use_texture_manager = False

class SaveGameItem(UI):
    """
    Элемент UI для отображения информации о сохраненной игре с анимацией при наведении.
    """
    
    def __init__(self, x: int, y: int, width: int, height: int, save_info: dict, on_select=None):
        """
        Инициализирует элемент сохраненной игры.
        
        Args:
            x (int): X-координата верхнего левого угла элемента.
            y (int): Y-координата верхнего левого угла элемента.
            width (int): Ширина элемента.
            height (int): Высота элемента.
            save_info (dict): Информация о сохраненной игре (имя, дата, время игры).
            on_select (callable, optional): Функция обратного вызова при выборе сохранения. По умолчанию None.
        """
        self.x = x
        self.y = y
        self.original_y = y  # Сохраняем оригинальную Y-координату для прокрутки
        self.width = width
        self.height = height
        self.save_info = save_info
        self.on_select = on_select
        self.hovered = False
        self.pressed = False
        
        # Параметры для анимации
        self.hover_animation_time = 0
        self.hover_animation_speed = 5.0  # скорость анимации
        self.pulse_animation_time = 0
        self.pulse_animation_speed = 2.0  # скорость пульсации
        self.glow_effect = 0.0   # эффект свечения при наведении
        
        # Цвета для текста и фона
        self.name_color = (255, 255, 255, 255)  # Белый цвет для имени
        self.info_color = (150, 150, 150, 255)  # Серый цвет для даты и времени
        self.border_color = (100, 130, 220, 255)  # Синеватый цвет для рамки
        self.bg_color = (20, 30, 60, 100)  # Темно-синий полупрозрачный фон
        
        # Создаем маленькие звездочки внутри элемента для анимации
        self.stars = []
        for _ in range(15):
            self.stars.append({
                "x": random.uniform(self.x + 10, self.x + self.width - 10),
                "y": random.uniform(self.y + 10, self.y + self.height - 10),
                "size": random.uniform(0.5, 1.2),
                "speed": random.uniform(1, 3),
                "brightness": random.uniform(0.1, 0.3),
                "angle": random.uniform(0, 2 * math.pi)
            })
    
    def contains_point(self, pos: Vector2) -> bool:
        """
        Проверяет, содержит ли элемент данную точку.
        
        Args:
            pos (Vector2): Позиция точки.
            
        Returns:
            bool: True если точка находится внутри элемента, False в противном случае.
        """
        return (self.x <= pos.x <= self.x + self.width and 
                self.y <= pos.y <= self.y + self.height)
    
    def on_click(self, pos: Vector2) -> bool:
        """
        Обрабатывает клик по элементу сохраненной игры.
        
        Args:
            pos (Vector2): Позиция клика.
            
        Returns:
            bool: True если клик был обработан, False в противном случае.
        """
        if self.contains_point(pos):
            self.pressed = True
            if self.on_select:
                self.on_select(self.save_info)
            return True
        return False
    
    def update(self, mouse_pos: Vector2):
        """
        Обновляет состояние элемента и его анимацию.
        
        Args:
            mouse_pos (Vector2): Текущая позиция мыши.
        """
        was_hovered = self.hovered
        self.hovered = self.contains_point(mouse_pos)
        
        # Анимация при наведении
        delta_time = pr.get_frame_time()
        
        # Обновляем время анимации наведения
        if self.hovered:
            self.hover_animation_time = min(1.0, self.hover_animation_time + delta_time * self.hover_animation_speed)
        else:
            self.hover_animation_time = max(0.0, self.hover_animation_time - delta_time * self.hover_animation_speed)
        
        # Обновляем время анимации пульсации
        self.pulse_animation_time += delta_time * self.pulse_animation_speed
        if self.pulse_animation_time > 2 * math.pi:
            self.pulse_animation_time -= 2 * math.pi
        
        # Расчет эффектов на основе времени анимации
        self.glow_effect = self.hover_animation_time
        
        # Обновляем звезды
        for star in self.stars:
            # При наведении звезды движутся быстрее и становятся ярче
            speed_mult = 1.0 + 2.0 * self.hover_animation_time
            brightness_mult = 1.0 + 1.5 * self.hover_animation_time
            
            # Обновляем позицию в зависимости от угла
            star["x"] += math.cos(star["angle"]) * star["speed"] * speed_mult * delta_time
            star["y"] += math.sin(star["angle"]) * star["speed"] * speed_mult * delta_time
            
            # Обновляем яркость
            star["brightness"] = min(1.0, star["brightness"] * brightness_mult)
            
            # Если звезда вышла за пределы элемента, возвращаем ее внутрь
            if (star["x"] < self.x + 5 or star["x"] > self.x + self.width - 5 or
                star["y"] < self.y + 5 or star["y"] > self.y + self.height - 5):
                star["x"] = random.uniform(self.x + 20, self.x + self.width - 20)
                star["y"] = random.uniform(self.y + 20, self.y + self.height - 20)
                star["angle"] = random.uniform(0, 2 * math.pi)
        
        # Сбрасываем состояние нажатия
        self.pressed = False
    
    def draw(self, *args, **kwargs):
        """
        Отрисовывает элемент сохраненной игры с анимацией.
        
        Args:
            *args: Переменные аргументы.
            **kwargs: Именованные аргументы.
        """
        # Рисуем фон элемента с эффектом при наведении
        bg_color = self.bg_color
        if self.hover_animation_time > 0.1:
            # Увеличиваем яркость и непрозрачность фона при наведении
            alpha_boost = int(100 * self.hover_animation_time)
            color_boost = int(30 * self.hover_animation_time)
            bg_color = (
                min(255, bg_color[0] + color_boost),
                min(255, bg_color[1] + color_boost),
                min(255, bg_color[2] + color_boost),
                min(255, bg_color[3] + alpha_boost)
            )
        
        # Проверяем, есть ли у элемента связанная текстура (screenshot)
        screenshot_path = self.save_info.get('screenshot')
        if use_texture_manager and screenshot_path and os.path.exists(screenshot_path):
            # Используем TextureManager для загрузки текстуры, если возможно
            try:
                texture_manager = TextureManager()
                # Загружаем текстуру, если она еще не загружена
                if screenshot_path not in texture_manager.__dict__.get('_TextureManager__textures', {}):
                    texture_manager.load(screenshot_path)
                    
                # Рисуем текстуру как фон, затем накладываем прямоугольник для прозрачности
                texture = texture_manager[screenshot_path]
                pr.draw_texture_ex(
                    texture,
                    pr.Vector2(self.x, self.y),
                    0,  # поворот
                    self.width / texture.width,  # масштаб
                    pr.Color(255, 255, 255, 180)  # полупрозрачный
                )
            except Exception as e:
                # При ошибке просто рисуем обычный фон
                print(f"Ошибка при загрузке скриншота: {e}")
                pr.draw_rectangle(int(self.x), int(self.y), int(self.width), int(self.height), pr.Color(*bg_color))
        else:
            # Обычный фон - убедимся, что все параметры целочисленные
            pr.draw_rectangle(int(self.x), int(self.y), int(self.width), int(self.height), pr.Color(*bg_color))
        
        # Рисуем звезды
        for star in self.stars:
            brightness = int(255 * star["brightness"])
            size = star["size"] * (1.0 + 0.5 * self.hover_animation_time)
            pr.draw_circle(
                int(star["x"]),
                int(star["y"]),
                size,
                pr.Color(brightness, brightness, brightness, brightness)
            )
        
        # Рисуем эффект свечения рамки при наведении
        if self.hover_animation_time > 0.05:
            # Создаем эффект свечения
            glow_thickness = int(2 + 3 * self.hover_animation_time)
            glow_alpha = int(100 * self.hover_animation_time)
            glow_color = (
                self.border_color[0],
                self.border_color[1],
                self.border_color[2],
                glow_alpha
            )
            
            # Рисуем внешнюю рамку с эффектом свечения
            for i in range(glow_thickness):
                pr.draw_rectangle_lines(
                    int(self.x - i), int(self.y - i),
                    int(self.width + i * 2), int(self.height + i * 2),
                    pr.Color(*glow_color)
                )
        
        # Рисуем основную рамку
        border_thickness = 2
        
        # Модификаторы для пульсации
        pulse_factor = (math.sin(self.pulse_animation_time) * 0.5 + 0.5) * self.hover_animation_time
        
        # Эффект свечения для границы
        glow_intensity = int(50 * self.glow_effect)
        border_color = (
            min(255, self.border_color[0] + glow_intensity),
            min(255, self.border_color[1] + glow_intensity),
            min(255, self.border_color[2] + glow_intensity),
            self.border_color[3]
        )
        
        pr.draw_rectangle_lines(self.x, self.y, self.width, self.height, pr.Color(*border_color))
        
        # Рисуем имя сохраненной игры с эффектом при наведении
        name_font_size = 24
        name_color = self.name_color
        
        if self.hover_animation_time > 0.1:
            # Увеличиваем яркость имени при наведении
            name_glow = int(55 * pulse_factor)
            name_color = (
                min(255, self.name_color[0] + name_glow),
                min(255, self.name_color[1] + name_glow),
                min(255, self.name_color[2] + name_glow),
                self.name_color[3]
            )
        
        pr.draw_text(
            self.save_info["name"],
            self.x + 20,
            self.y + 15,
            name_font_size,
            pr.Color(*name_color)
        )
        
        # Рисуем дату сохранения
        info_font_size = 18
        info_color = self.info_color
        
        if self.hover_animation_time > 0.1:
            # Увеличиваем яркость информации при наведении
            info_glow = int(35 * pulse_factor)
            info_color = (
                min(255, self.info_color[0] + info_glow),
                min(255, self.info_color[1] + info_glow),
                min(255, self.info_color[2] + info_glow),
                self.info_color[3]
            )
        
        date_text = f"Дата: {self.save_info['date']}"
        pr.draw_text(
            date_text,
            self.x + 20,
            self.y + 15 + name_font_size + 5,
            info_font_size,
            pr.Color(*info_color)
        )
        
        # Рисуем время игры
        time_text = f"Время игры: {self.save_info['play_time']}"
        pr.draw_text(
            time_text,
            self.x + 20,
            self.y + 15 + name_font_size + 5 + info_font_size + 5,
            info_font_size,
            pr.Color(*info_color)
        )
