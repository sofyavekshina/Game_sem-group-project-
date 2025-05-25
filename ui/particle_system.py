"""
Модуль для системы частиц.
"""
import pyray as pr
import random
import math
import time
from datetime import datetime
from baselogic.math import Vector2

def get_time_based_palette():
    """
    Возвращает палитру цветов, зависящую от текущего времени суток.
    
    Returns:
        tuple: кортеж из трех списков цветов (primary_colors, secondary_colors, bg_colors)
    """
    # Определяем текущий час
    current_hour = datetime.now().hour
    
    # Утро (5:00 - 11:59)
    if 5 <= current_hour < 12:
        primary_colors = [
            (255, 180, 50, 220),  # ярко-оранжевые частицы
            (255, 220, 100, 200),  # желтые частицы
            (255, 255, 200, 180),  # светло-желтые частицы
            (230, 150, 30, 190),   # темно-оранжевые частицы
            (255, 200, 120, 210),  # персиковые частицы
        ]
        secondary_colors = [
            (130, 200, 255, 180),  # голубые частицы
            (180, 230, 255, 160),  # светло-голубые частицы
        ]
        bg_colors = [
            (20, 15, 35),  # темно-синий верх
            (50, 40, 80)   # синий низ
        ]
    
    # День (12:00 - 17:59)
    elif 12 <= current_hour < 18:
        primary_colors = [
            (100, 180, 255, 220),  # голубые частицы
            (140, 210, 255, 200),  # светло-голубые частицы
            (200, 240, 255, 180),  # очень светлые голубые частицы
            (70, 150, 255, 190),   # синие частицы
            (160, 220, 255, 210),  # лазурные частицы
        ]
        secondary_colors = [
            (255, 255, 255, 180),  # белые частицы
            (220, 240, 255, 160),  # бледно-голубые частицы
        ]
        bg_colors = [
            (5, 5, 20),    # темно-синий верх
            (20, 20, 50)   # синий низ
        ]
    
    # Вечер (18:00 - 21:59)
    elif 18 <= current_hour < 22:
        primary_colors = [
            (255, 100, 50, 220),   # оранжево-красные частицы
            (255, 150, 80, 200),   # оранжевые частицы
            (255, 200, 150, 180),  # светло-оранжевые частицы
            (200, 70, 40, 190),    # темно-красные частицы
            (255, 170, 100, 210),  # персиковые частицы
        ]
        secondary_colors = [
            (100, 80, 200, 180),   # фиолетовые частицы
            (150, 120, 220, 160),  # светло-фиолетовые частицы
        ]
        bg_colors = [
            (15, 10, 30),  # темно-фиолетовый верх
            (40, 20, 60)   # фиолетовый низ
        ]
    
    # Ночь (22:00 - 4:59)
    else:
        primary_colors = [
            (80, 100, 255, 220),   # синие частицы
            (120, 140, 255, 200),  # светло-синие частицы
            (170, 180, 255, 180),  # бледно-синие частицы
            (50, 70, 200, 190),    # темно-синие частицы
            (100, 120, 240, 210),  # индиго частицы
        ]
        secondary_colors = [
            (150, 100, 255, 180),  # фиолетовые частицы
            (200, 150, 255, 160),  # светло-фиолетовые частицы
        ]
        bg_colors = [
            (5, 5, 15),   # черно-синий верх
            (15, 15, 35)  # темно-синий низ
        ]
    
    return primary_colors, secondary_colors, bg_colors

def blend_color(color1, color2, factor):
    """
    Смешивает два цвета с заданным коэффициентом.
    
    Args:
        color1: Первый цвет (r, g, b) или (r, g, b, a).
        color2: Второй цвет (r, g, b) или (r, g, b, a).
        factor: Коэффициент смешивания от 0.0 до 1.0 (0.0 - чистый color1, 1.0 - чистый color2).
    
    Returns:
        tuple: Смешанный цвет (r, g, b) или (r, g, b, a) в зависимости от входных данных.
    """
    factor = max(0.0, min(1.0, factor))  # Ограничиваем фактор диапазоном [0, 1]
    
    # Определяем, содержат ли цвета альфа-канал
    has_alpha = len(color1) == 4 and len(color2) == 4
    
    # Смешиваем RGB компоненты
    r = int(color1[0] * (1 - factor) + color2[0] * factor)
    g = int(color1[1] * (1 - factor) + color2[1] * factor)
    b = int(color1[2] * (1 - factor) + color2[2] * factor)
    
    # Если есть альфа-канал, смешиваем и его
    if has_alpha:
        a = int(color1[3] * (1 - factor) + color2[3] * factor)
        return (r, g, b, a)
    else:
        return (r, g, b)

def hsv_to_rgb(h, s, v):
    """
    Конвертирует HSV в RGB.
    
    Args:
        h (float): Оттенок (0-1).
        s (float): Насыщенность (0-1).
        v (float): Яркость (0-1).
        
    Returns:
        tuple: (r, g, b) значения от 0 до 255.
    """
    if s == 0.0:
        return int(v * 255), int(v * 255), int(v * 255)
        
    i = int(h * 6)
    f = (h * 6) - i
    p = v * (1 - s)
    q = v * (1 - s * f)
    t = v * (1 - s * (1 - f))
    
    i %= 6
    
    if i == 0:
        r, g, b = v, t, p
    elif i == 1:
        r, g, b = q, v, p
    elif i == 2:
        r, g, b = p, v, t
    elif i == 3:
        r, g, b = p, q, v
    elif i == 4:
        r, g, b = t, p, v
    else:
        r, g, b = v, p, q
    
    return int(r * 255), int(g * 255), int(b * 255)

class Particle:
    """
    Класс, представляющий отдельную частицу с различными формами.
    """
    # Типы форм частиц
    SHAPE_CIRCLE = 0
    SHAPE_SQUARE = 1
    SHAPE_STAR = 2
    
    def __init__(self, position: Vector2, velocity: Vector2, color, size: float = 2.0, 
                 life: float = 1.0, shape_type: int = None, rotation: float = 0.0, 
                 rotation_speed: float = 0.0):
        """
        Инициализирует частицу.
        
        Args:
            position (Vector2): Начальная позиция частицы.
            velocity (Vector2): Скорость и направление движения частицы.
            color: Цвет частицы.
            size (float): Размер частицы.
            life (float): Время жизни частицы в секундах.
            shape_type (int): Тип формы частицы (круг, квадрат, звезда и т.д.).
                Если None, будет выбран случайный тип.
            rotation (float): Начальный угол поворота для фигур.
            rotation_speed (float): Скорость вращения фигуры в радианах/сек.
        """
        self.position = position
        self.velocity = velocity
        self.color = color
        self.size = size
        self.max_life = life
        self.life = life
        self.is_alive = True
        
        # Если тип формы не указан, выбираем случайный
        if shape_type is None:
            self.shape_type = random.choice([
                self.SHAPE_CIRCLE, 
                self.SHAPE_SQUARE, 
                self.SHAPE_STAR
            ])
        else:
            self.shape_type = shape_type
            
        # Параметры вращения для не-круглых фигур
        self.rotation = rotation
        self.rotation_speed = rotation_speed
        
    def update(self, delta_time: float):
        """
        Обновляет состояние частицы.
        
        Args:
            delta_time (float): Время, прошедшее с последнего обновления.
        """
        self.position.x += self.velocity.x * delta_time
        self.position.y += self.velocity.y * delta_time
        self.life -= delta_time
        
        # Обновляем вращение не-круглых фигур
        if self.shape_type != self.SHAPE_CIRCLE:
            self.rotation += self.rotation_speed * delta_time
        
        if self.life <= 0:
            self.is_alive = False
        
    def draw(self):
        """
        Отрисовывает частицу в зависимости от её формы.
        """
        # Прозрачность постепенно уменьшается со временем
        # Плавное появление и исчезновение для более естественного эффекта
        fade_in_factor = min(1.0, self.life / (self.max_life * 0.2))  # 20% времени на появление
        fade_out_factor = min(1.0, self.life / (self.max_life * 0.5))  # 50% времени на исчезновение
        alpha = max(0, min(255, int(255 * fade_in_factor * fade_out_factor)))
        
        # Обеспечиваем, что все компоненты цвета находятся в диапазоне 0-255
        r = max(0, min(255, self.color[0]))
        g = max(0, min(255, self.color[1]))
        b = max(0, min(255, self.color[2]))
        
        color = (r, g, b, alpha)
        
        # Размер может плавно меняться со временем (небольшая пульсация)
        life_factor = self.life / self.max_life
        pulse = math.sin(life_factor * math.pi * 4) * 0.1 + 0.9
        size = max(0.1, self.size * life_factor * pulse)
        
        # Отрисовываем частицу в зависимости от типа
        if self.shape_type == self.SHAPE_CIRCLE:
            # Круглая частица
            pr.draw_circle(int(self.position.x), int(self.position.y), size, pr.Color(*color))
            
        elif self.shape_type == self.SHAPE_SQUARE:
            # Квадратная частица с вращением
            x, y = int(self.position.x), int(self.position.y)
            half_size = size / 2
            
            # Используем push/pop matrix для вращения квадрата вокруг своего центра
            pr.begin_mode_2d(pr.Camera2D(
                pr.Vector2(x, y),  # центр вращения
                pr.Vector2(x, y),  # смещение
                self.rotation * 180 / math.pi,  # угол в градусах
                1.0                # масштаб
            ))
            
            # Рисуем квадрат с центром в (0,0) матрицы
            pr.draw_rectangle(
                int(-half_size), int(-half_size), 
                int(size), int(size), 
                pr.Color(*color)
            )
            
            pr.end_mode_2d()
            
        elif self.shape_type == self.SHAPE_STAR:
            # Звездообразная частица
            x, y = int(self.position.x), int(self.position.y)
            points = 5  # Пятиконечная звезда
            outer_radius = size
            inner_radius = size * 0.4
            
            # Рисуем звезду с вращением
            pr.begin_mode_2d(pr.Camera2D(
                pr.Vector2(x, y),  # центр вращения
                pr.Vector2(x, y),  # смещение
                self.rotation * 180 / math.pi,  # угол в градусах
                1.0                # масштаб
            ))
            
            # Рисуем звезду путем соединения точек
            for i in range(points * 2):
                # Чередуем внешний и внутренний радиус
                radius = outer_radius if i % 2 == 0 else inner_radius
                angle = (i * math.pi / points) + (math.pi / 2)  # Поворот для правильной ориентации
                
                px = math.cos(angle) * radius
                py = math.sin(angle) * radius
                
                # Для первой точки просто запоминаем, для остальных соединяем с предыдущей
                if i == 0:
                    first_x, first_y = px, py
                    prev_x, prev_y = px, py
                else:
                    pr.draw_line(
                        int(prev_x), int(prev_y),
                        int(px), int(py),
                        pr.Color(*color)
                    )
                    prev_x, prev_y = px, py
            
            # Замыкаем фигуру
            pr.draw_line(
                int(prev_x), int(prev_y),
                int(first_x), int(first_y),
                pr.Color(*color)
            )
            
            pr.end_mode_2d()

class ParticleSystem:
    """
    Система управления частицами с расширенной настройкой движения.
    """
    def __init__(self, position: Vector2, colors=None, emission_rate: float = 5.0, 
                 particle_life: float = 2.0, min_speed: float = 10.0, max_speed: float = 50.0,
                 direction: Vector2 = None, spread_angle: float = 360.0):
        """
        Инициализирует систему частиц.
        
        Args:
            position (Vector2): Позиция эмиттера частиц.
            colors: Список цветов для частиц.
            emission_rate (float): Количество частиц, создаваемых в секунду.
            particle_life (float): Среднее время жизни частицы в секундах.
            min_speed (float): Минимальная скорость частиц.
            max_speed (float): Максимальная скорость частиц.
            direction (Vector2): Базовое направление движения частиц.
                Если None, частицы разлетаются во все стороны.
            spread_angle (float): Угол разброса частиц в градусах (0-360).
                При 0 все частицы летят строго в одном направлении,
                при 360 - разлетаются случайно во все стороны.
        """
        self.position = position
        self.colors = colors or [(255, 255, 255, 255)]
        self.emission_rate = emission_rate
        self.particle_life = particle_life
        self.min_speed = min_speed
        self.max_speed = max_speed
        self.particles = []
        self.emission_accumulator = 0
        self.active = True
        
        # Настройка направления и угла разброса
        self.direction = direction
        if self.direction is not None:
            # Нормализуем вектор направления для единичного вектора
            magnitude = math.sqrt(self.direction.x**2 + self.direction.y**2)
            if magnitude > 0:
                self.direction.x /= magnitude
                self.direction.y /= magnitude
                
            # Вычисляем базовый угол направления в радианах
            self.base_angle = math.atan2(self.direction.y, self.direction.x)
        else:
            # По умолчанию направление не задано
            self.base_angle = 0
            
        # Переводим угол разброса из градусов в радианы
        self.spread_angle_rad = math.radians(min(360.0, max(0.0, spread_angle)))
        
    def update(self, delta_time: float):
        """
        Обновляет систему частиц.
        
        Args:
            delta_time (float): Время, прошедшее с последнего обновления.
        """
        # Удаляем неактивные частицы
        self.particles = [p for p in self.particles if p.is_alive]
        
        # Обновляем существующие частицы
        for particle in self.particles:
            particle.update(delta_time)
        
        # Создаем новые частицы
        if self.active:
            self.emission_accumulator += delta_time
            particles_to_emit = int(self.emission_accumulator * self.emission_rate)
            self.emission_accumulator -= particles_to_emit / self.emission_rate
            
            for _ in range(particles_to_emit):
                self._emit_particle()
    
    def _emit_particle(self):
        """
        Создает новую частицу с учетом настроек направления и разброса.
        """
        # Определяем направление с учетом настроек
        if self.direction is None or self.spread_angle_rad >= 2 * math.pi:
            # Полный случайный разброс (360 градусов)
            angle = random.uniform(0, 2 * math.pi)
        else:
            # Направленное движение с заданным углом разброса
            half_spread = self.spread_angle_rad / 2
            angle = self.base_angle + random.uniform(-half_spread, half_spread)
        
        # Случайная скорость в заданном диапазоне
        speed = random.uniform(self.min_speed, self.max_speed)
        velocity = Vector2(speed * math.cos(angle), speed * math.sin(angle))
        
        # Небольшое случайное смещение позиции для более естественного эффекта
        offset_x = random.uniform(-2, 2)
        offset_y = random.uniform(-2, 2)
        
        # Случайный цвет из списка
        color = random.choice(self.colors)
        
        # Случайное время жизни с небольшой вариацией
        life = random.uniform(self.particle_life * 0.8, self.particle_life * 1.2)
        
        # Размер частицы - зависит от скорости (быстрые частицы мельче)
        speed_factor = 1.0 - (speed - self.min_speed) / (self.max_speed - self.min_speed) * 0.5
        size = random.uniform(1.0, 3.0) * speed_factor
        
        # Создаем частицу
        particle = Particle(
            Vector2(self.position.x + offset_x, self.position.y + offset_y),
            velocity,
            color,
            size,
            life
        )
        
        self.particles.append(particle)
    
    def draw(self):
        """
        Отрисовывает все частицы.
        """
        for particle in self.particles:
            particle.draw()
