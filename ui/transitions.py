"""
Модуль для анимации переходов между экранами.
"""
import pyray as pr

class Transition:
    """
    Базовый класс для переходов между экранами.
    """
    def __init__(self, duration: float = 0.5):
        """
        Инициализирует переход.
        
        Args:
            duration (float): Продолжительность перехода в секундах.
        """
        self.duration = duration
        self.timer = 0
        self.active = False
        self.complete = False
        self.direction = 1  # 1 для перехода вперед, -1 для перехода назад
        
    def start(self, forward: bool = True):
        """
        Запускает переход.
        
        Args:
            forward (bool): True для перехода вперед, False для перехода назад.
        """
        self.active = True
        self.complete = False
        self.timer = 0 if forward else self.duration
        self.direction = 1 if forward else -1
        
    def update(self, delta_time: float):
        """
        Обновляет состояние перехода.
        
        Args:
            delta_time (float): Время, прошедшее с последнего обновления.
        """
        if not self.active:
            return
            
        self.timer += delta_time * self.direction
        
        if self.timer >= self.duration or self.timer <= 0:
            self.active = False
            self.complete = True
            self.timer = max(0, min(self.duration, self.timer))
    
    def get_alpha(self):
        """
        Возвращает текущее значение альфа-канала для перехода.
        
        Returns:
            float: Значение от 0 до 1.
        """
        if not self.active and not self.complete:
            return 0 if self.direction > 0 else 1
            
        return min(1, max(0, self.timer / self.duration))
        
    def draw(self, screen_width: int, screen_height: int):
        """
        Отрисовывает эффект перехода.
        
        Args:
            screen_width (int): Ширина экрана.
            screen_height (int): Высота экрана.
        """
        pass

class FadeTransition(Transition):
    """
    Переход затемнением (fade).
    """
    def draw(self, screen_width: int, screen_height: int):
        """
        Отрисовывает эффект затемнения.
        
        Args:
            screen_width (int): Ширина экрана.
            screen_height (int): Высота экрана.
        """
        if not self.active and not self.complete:
            return
            
        alpha = int(255 * self.get_alpha())
        pr.draw_rectangle(0, 0, screen_width, screen_height, pr.Color(0, 0, 0, alpha))

class SlideTransition(Transition):
    """
    Переход сдвигом (slide).
    """
    def __init__(self, duration: float = 0.5, direction: str = "right"):
        """
        Инициализирует переход.
        
        Args:
            duration (float): Продолжительность перехода в секундах.
            direction (str): Направление перехода: "right", "left", "up", "down".
        """
        super().__init__(duration)
        self.slide_direction = direction
        
    def draw(self, screen_width: int, screen_height: int):
        """
        Отрисовывает эффект сдвига.
        
        Args:
            screen_width (int): Ширина экрана.
            screen_height (int): Высота экрана.
        """
        if not self.active and not self.complete:
            return
            
        alpha = self.get_alpha()
        
        # Рассчитываем сдвиг в зависимости от направления
        offset_x = 0
        offset_y = 0
        
        if self.slide_direction == "right":
            offset_x = int((1 - alpha) * screen_width)
        elif self.slide_direction == "left":
            offset_x = int((alpha - 1) * screen_width)
        elif self.slide_direction == "down":
            offset_y = int((1 - alpha) * screen_height)
        elif self.slide_direction == "up":
            offset_y = int((alpha - 1) * screen_height)
            
        pr.draw_rectangle(offset_x, offset_y, screen_width, screen_height, pr.BLACK)