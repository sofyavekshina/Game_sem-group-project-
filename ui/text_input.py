"""
Модуль для текстового поля ввода.
"""
import pyray as pr
import math
import time
from ui.abstract_ui import UI
from baselogic.math import Vector2

class TextInput(UI):
    """
    Класс для текстового поля ввода с анимацией, выделением при фокусе и курсором.
    """
    
    def __init__(self, x: int, y: int, width: int, height: int, 
                 placeholder: str = "Введите текст...", 
                 font_size: int = 20,
                 text_color=(255, 255, 255, 255),
                 border_color=(100, 100, 255, 255),
                 background_color=(0, 0, 40, 180),
                 max_length: int = 20,
                 on_enter_callback=None):
        """
        Инициализирует текстовое поле ввода.
        
        Args:
            x (int): X-координата верхнего левого угла поля.
            y (int): Y-координата верхнего левого угла поля.
            width (int): Ширина поля.
            height (int): Высота поля.
            placeholder (str): Текст-подсказка, когда поле пустое.
            font_size (int): Размер шрифта.
            text_color (tuple): Цвет текста (r,g,b,a).
            border_color (tuple): Цвет границы (r,g,b,a).
            background_color (tuple): Цвет фона (r,g,b,a).
            max_length (int): Максимальная длина вводимого текста.
            on_enter_callback (callable): Функция, вызываемая при нажатии Enter.
        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.placeholder = placeholder
        self.font_size = font_size
        self.text_color = text_color
        self.border_color = border_color
        self.background_color = background_color
        self.focused = False
        self.text = ""
        self.max_length = max_length
        self.on_enter_callback = on_enter_callback
        
        # Для анимации и курсора
        self.cursor_visible = True
        self.cursor_timer = 0
        self.cursor_blink_rate = 0.5  # Скорость мигания курсора в секундах
        self.last_time = time.time()
        
        # Анимация выделения и свечения
        self.focus_animation = 0.0  # От 0 до 1
        self.glow_intensity = 0.0  # От 0 до 1
        self.animation_speed = 5.0  # Скорость анимации
        
        # Защита от повторного ввода
        self.key_pressed = False
    
    def on_click(self, pos: Vector2) -> bool:
        """
        Обрабатывает клик по полю ввода.
        
        Args:
            pos (Vector2): Позиция клика.
            
        Returns:
            bool: True, если клик был по полю, False в противном случае.
        """
        # Проверяем, попал ли клик внутрь поля
        if (self.x <= pos.x <= self.x + self.width and
            self.y <= pos.y <= self.y + self.height):
            self.focused = True
            return True
        else:
            self.focused = False
            return False
    
    def update(self):
        """
        Обновляет состояние поля ввода, включая анимации и обработку ввода.
        """
        current_time = time.time()
        delta_time = current_time - self.last_time
        self.last_time = current_time
        
        # Обновление анимаций
        if self.focused:
            self.focus_animation = min(1.0, self.focus_animation + delta_time * self.animation_speed)
            self.glow_intensity = 0.5 + 0.5 * math.sin(current_time * 2)
        else:
            self.focus_animation = max(0.0, self.focus_animation - delta_time * self.animation_speed)
            self.glow_intensity = 0.0
        
        # Мигание курсора
        self.cursor_timer += delta_time
        if self.cursor_timer >= self.cursor_blink_rate:
            self.cursor_visible = not self.cursor_visible
            self.cursor_timer = 0
        
        # Обработка ввода, только если поле в фокусе
        if self.focused:
            # Получаем нажатую клавишу
            key = pr.get_key_pressed()
            
            # Обработка нажатия Enter
            if pr.is_key_pressed(getattr(pr, 'KEY_ENTER', 28)) and self.on_enter_callback and self.text:
                self.on_enter_callback(self.text)
                return
            
            # Обработка Backspace
            if pr.is_key_pressed(getattr(pr, 'KEY_BACKSPACE', 259)):
                self.text = self.text[:-1] if self.text else ""
                self.key_pressed = True
            elif pr.is_key_down(getattr(pr, 'KEY_BACKSPACE', 259)) and time.time() - current_time > 0.5 and not self.key_pressed:
                # Удерживание Backspace для быстрого удаления
                self.text = self.text[:-1] if self.text else ""
                self.key_pressed = True
            
            # Обработка обычного ввода
            char = pr.get_char_pressed()
            while char != 0:
                # Проверка на ASCII символы и максимальную длину
                if 32 <= char <= 126 and len(self.text) < self.max_length:  # Стандартные ASCII символы
                    self.text += chr(char)
                char = pr.get_char_pressed()  # Проверяем следующий символ
            
            # Сброс флага нажатия клавиши
            if pr.get_key_pressed() == 0:
                self.key_pressed = False
        
        # Проверка клика вне поля для снятия фокуса
        if pr.is_mouse_button_pressed(getattr(pr, 'MOUSE_BUTTON_LEFT', 0)):
            mouse_pos = pr.get_mouse_position()
            if not (self.x <= mouse_pos.x <= self.x + self.width and
                    self.y <= mouse_pos.y <= self.y + self.height):
                self.focused = False
    
    def draw(self, *args, **kwargs):
        """
        Отрисовывает поле ввода с анимациями.
        
        Args:
            *args: Переменные аргументы.
            **kwargs: Именованные аргументы.
        """
        # Расчет цветов с учетом анимации фокуса
        bg_color = self.background_color
        border_color = self.border_color
        
        if self.focus_animation > 0:
            # Усиливаем яркость границы при фокусе
            glow_amount = int(50 * self.focus_animation * (0.7 + 0.3 * self.glow_intensity))
            r, g, b, a = border_color
            r = min(255, r + glow_amount)
            g = min(255, g + glow_amount)
            b = min(255, b + glow_amount)
            border_color = (r, g, b, a)
            
            # Слегка осветляем фон при фокусе
            r, g, b, a = bg_color
            bg_alpha = min(255, a + int(75 * self.focus_animation))
            bg_color = (r, g, b, bg_alpha)
        
        # Рисуем фон
        pr.draw_rectangle(
            self.x, self.y, 
            self.width, self.height,
            pr.Color(*bg_color)
        )
        
        # Рисуем границу с эффектом свечения
        border_thickness = 2 + int(2 * self.focus_animation)
        pr.draw_rectangle_lines_ex(
            pr.Rectangle(self.x, self.y, self.width, self.height),
            border_thickness,
            pr.Color(*border_color)
        )
        
        # Расчет параметров текста
        text_to_display = self.text if self.text else self.placeholder
        text_color = self.text_color if self.text else (
            self.text_color[0] // 2,
            self.text_color[1] // 2,
            self.text_color[2] // 2,
            self.text_color[3] // 2
        )
        
        # Расчет положения текста (выравнивание по вертикали по центру)
        text_width = pr.measure_text(text_to_display, self.font_size)
        text_x = self.x + 10  # Отступ слева
        text_y = self.y + (self.height - self.font_size) // 2
        
        # Рисуем текст
        pr.draw_text(
            text_to_display,
            text_x, text_y,
            self.font_size,
            pr.Color(*text_color)
        )
        
        # Рисуем курсор, если поле в фокусе и курсор видим
        if self.focused and self.cursor_visible:
            cursor_x = text_x + text_width  # Позиция после последнего символа
            cursor_height = self.font_size
            cursor_y = text_y
            
            # Рисуем мигающий курсор
            pr.draw_line(
                int(cursor_x), int(cursor_y),
                int(cursor_x), int(cursor_y + cursor_height),
                pr.Color(*self.text_color)
            )
    
    def get_text(self) -> str:
        """
        Возвращает текущий текст ввода.
        
        Returns:
            str: Текст в поле ввода.
        """
        return self.text
    
    def set_text(self, text: str) -> None:
        """
        Устанавливает текст в поле ввода.
        
        Args:
            text (str): Новый текст.
        """
        self.text = text[:self.max_length]  # Ограничиваем по максимальной длине