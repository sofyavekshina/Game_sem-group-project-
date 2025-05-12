"""
Модуль для системы частиц.
"""
import pyray as pr
import random
import math
from baselogic.math import Vector2

class Particle:
    """
    Класс, представляющий отдельную частицу.
    """
    def __init__(self, position: Vector2, velocity: Vector2, color, size: float = 2.0, life: float = 1.0):
        """
        Инициализирует частицу.
        
        Args:
            position (Vector2): Начальная позиция частицы.
            velocity (Vector2): Скорость и направление движения частицы.
            color: Цвет частицы.
            size (float): Размер частицы.
            life (float): Время жизни частицы в секундах.
        """
        self.position = position
        self.velocity = velocity
        self.color = color
        self.size = size
        self.max_life = life
        self.life = life
        self.is_alive = True
        
    def update(self, delta_time: float):
        """
        Обновляет состояние частицы.
        
        Args:
            delta_time (float): Время, прошедшее с последнего обновления.
        """
        self.position.x += self.velocity.x * delta_time
        self.position.y += self.velocity.y * delta_time
        self.life -= delta_time
        
        if self.life <= 0:
            self.is_alive = False
        
    def draw(self):
        """
        Отрисовывает частицу.
        """
        # Прозрачность уменьшается с течением времени
        alpha = max(0, min(255, int(255 * (self.life / self.max_life))))
        
        # Обеспечиваем, что все компоненты цвета находятся в диапазоне 0-255
        r = max(0, min(255, self.color[0]))
        g = max(0, min(255, self.color[1]))
        b = max(0, min(255, self.color[2]))
        
        color = (r, g, b, alpha)
        
        # Размер может уменьшаться с течением времени
        size = max(0.1, self.size * (self.life / self.max_life))
        
        pr.draw_circle(int(self.position.x), int(self.position.y), size, pr.Color(*color))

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