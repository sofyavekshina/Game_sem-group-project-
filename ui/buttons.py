'''Кнопка'''
import math
import pyray as pr
from ui.abstract_ui import UI
from baselogic.math import Vector2

# Пробуем импортировать менеджеры для использования ресурсов из базовой игры
try:
    from managers.fonts import FontManager
    use_font_manager = True
except ImportError:
    use_font_manager = False

# Пробуем импортировать SoundManager для звуковых эффектов
try:
    from ui.sound_manager import SoundManager
    use_sound_manager = True
except ImportError:
    use_sound_manager = False

class Button(UI):
    """
    Класс кнопки с текстом, обводкой, возможностью добавления фона и анимацией при наведении.
    """

    def __init__(self, x: int, y: int, width: int, height: int, text: str, font_size: int = 20,
                callback=None, text_color=(255, 255, 255, 255), border_color=(255, 255, 255, 255),
                background_color=None, hover_color=None):
        """
        Инициализирует кнопку.

        Args:
            x (int): X-координата верхнего левого угла кнопки.
            y (int): Y-координата верхнего левого угла кнопки.
            width (int): Ширина кнопки.
            height (int): Высота кнопки.
            text (str): Текст на кнопке.
            font_size (int, optional): Размер шрифта. 
                                                    По умолчанию 20.
            callback (callable, optional): Функция обратного вызова при нажатии на кнопку. 
                                                    По умолчанию None.
            text_color (tuple, optional): Цвет текста (r,g,b,a). 
                                                    По умолчанию белый (255, 255, 255, 255).
            border_color (tuple, optional): Цвет обводки (r,g,b,a). 
                                                    По умолчанию белый (255, 255, 255, 255).
            background_color (tuple, optional): Цвет фона кнопки (r,g,b,a). 
                                                    По умолчанию None (без фона).
            hover_color (tuple, optional): Цвет фона при наведении (r,g,b,a). 
                                                    По умолчанию None.
        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.font_size = font_size
        self.callback = callback
        self.text_color = text_color
        self.border_color = border_color
        self.background_color = background_color
        self.hover_color = hover_color if hover_color else background_color
        self.hovered = False
        self.pressed = False

        # Параметры для анимации
        self.hover_animation_time = 0
        self.hover_animation_speed = 5.0  # скорость анимации
        self.pulse_animation_time = 0
        self.pulse_animation_speed = 2.0  # скорость пульсации
        self.scale_effect = 0.0  # эффект увеличения при наведении
        self.glow_effect = 0.0   # эффект свечения при наведении

    def contains_point(self, pos: Vector2) -> bool:
        """
        Проверяет, содержит ли кнопка данную точку.
        Упрощенная и более надежная реализация.
        
        Args:
            pos (Vector2): Позиция точки.

        Returns:
            bool: True если точка находится внутри кнопки, False в противном случае.
        """
        try:
            # Используем самый простой и надежный способ проверки
            # Извлекаем координаты точки
            pos_x = getattr(pos, 'x', 0)
            pos_y = getattr(pos, 'y', 0)
            
            # Если pos - это tuple или list, извлекаем координаты иначе
            if isinstance(pos, (tuple, list)) and len(pos) >= 2:
                pos_x = pos[0]
                pos_y = pos[1]
                
            # Простая проверка попадания точки в прямоугольник
            result = (pos_x >= self.x and 
                      pos_x <= self.x + self.width and
                      pos_y >= self.y and 
                      pos_y <= self.y + self.height)
                      

            return result
        except Exception as e:
            # В случае любых ошибок выводим сообщение и возвращаем False
            print(f"Критическая ошибка при проверке столкновения: {e}")
            return False
    
    def on_click(self, pos: Vector2) -> bool:
        """
        Обрабатывает клик по кнопке с дополнительной отладочной информацией.
        
        Args:
            pos (Vector2): Позиция клика.

        Returns:
            bool: True если клик был обработан, False в противном случае.
        """
        try:
            # Извлекаем координаты точки из разных типов данных
            mouse_x, mouse_y = 0, 0
            
            # Если pos - это Vector2 или похожий объект
            if hasattr(pos, 'x') and hasattr(pos, 'y'):
                mouse_x = float(pos.x)
                mouse_y = float(pos.y)
            # Если pos - это tuple или list
            elif isinstance(pos, (tuple, list)) and len(pos) >= 2:
                mouse_x = float(pos[0])
                mouse_y = float(pos[1])
            
            # Улучшенная проверка попадания точки в прямоугольник с отладкой
            is_clicked = (mouse_x >= self.x and 
                          mouse_x <= self.x + self.width and
                          mouse_y >= self.y and 
                          mouse_y <= self.y + self.height)
            
            # Отладочная информация для проверки области клика
            print(f"Кнопка '{self.text}': мышь({mouse_x:.1f}, {mouse_y:.1f}), область({self.x:.1f}, {self.y:.1f}, {self.width:.1f}, {self.height:.1f}), попадание: {is_clicked}")
            

            
            if is_clicked:
                self.pressed = True
                
                # Воспроизводим звук нажатия, если доступен SoundManager
                if use_sound_manager:
                    try:
                        from ui.sound_manager import SoundManager
                        sm = SoundManager()
                        sm.play_sound("button_click")
                    except Exception as e:
                        print(f"Не удалось воспроизвести звук нажатия кнопки: {e}")
                
                # Вызываем обратный вызов, если он есть
                if self.callback:
                    try:
                        self.callback()
                    except Exception as e:
                        print(f"Ошибка при вызове callback кнопки '{self.text}': {e}")
                    
                return True
            return False
        except Exception as e:
            # Глобальный обработчик всех ошибок в методе
            print(f"Критическая ошибка в методе on_click кнопки '{getattr(self, 'text', 'Unknown')}': {e}")
            return False
    
    def update(self, mouse_pos: Vector2):
        """
        Обновляет состояние кнопки (наведение мыши и анимации)
        с улучшенной обработкой ошибок и отладочной информацией.
        
        Args:
            mouse_pos (Vector2): Текущая позиция мыши.
        """
        try:
            was_hovered = self.hovered
            
            # Извлекаем координаты мыши из объекта
            try:
                mouse_x = getattr(mouse_pos, 'x', 0)
                mouse_y = getattr(mouse_pos, 'y', 0)
                
                # Если mouse_pos - это tuple или list, извлекаем координаты иначе
                if isinstance(mouse_pos, (tuple, list)) and len(mouse_pos) >= 2:
                    mouse_x = mouse_pos[0]
                    mouse_y = mouse_pos[1]
                    
                # Явно преобразуем координаты в числа для безопасности
                mouse_x = float(mouse_x)
                mouse_y = float(mouse_y)
                
                # Простая проверка попадания точки в прямоугольник
                self.hovered = (mouse_x >= self.x and 
                                mouse_x <= self.x + self.width and
                                mouse_y >= self.y and 
                                mouse_y <= self.y + self.height)
            except Exception as e:
                print(f"Ошибка при проверке наведения на кнопку '{self.text}': {e}")
                # В случае ошибки предполагаем, что кнопка не в наведении
                self.hovered = False
            
            # Если статус наведения изменился и на кнопку навели, воспроизводим звук
            if self.hovered and not was_hovered:
                if use_sound_manager:
                    try:
                        from ui.sound_manager import SoundManager
                        sm = SoundManager()
                        sm.play_sound("button_hover")
                    except Exception as e:
                        print(f"Не удалось воспроизвести звук наведения: {e}")
            
            # Получаем время кадра безопасно
            try:
                delta_time = pr.get_frame_time()
            except Exception as e:
                print(f"Ошибка при получении времени кадра: {e}")
                # Если не удалось получить время кадра, используем маленькое фиксированное значение
                delta_time = 0.016  # ~60 FPS
            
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
            self.scale_effect = 0.05 * self.hover_animation_time
            self.glow_effect = self.hover_animation_time
            
            # Если только что навели на кнопку, воспроизводим звук наведения
            if not was_hovered and self.hovered:
                if use_sound_manager:
                    try:
                        # Импортируем SoundManager внутри блока try
                        from ui.sound_manager import SoundManager
                        # Создаем менеджер звука
                        sm = SoundManager()
                        sm.play_sound("button_hover")
                    except Exception as e:
                        # Если звук не найден или произошла ошибка, просто продолжаем работу
                        print(f"Не удалось воспроизвести звук наведения: {e}")
        except Exception as e:
            # Глобальный обработчик для любых ошибок в методе update
            print(f"Общая ошибка при обновлении кнопки: {e}")
        
        # Сбрасываем состояние нажатия
        self.pressed = False

    def draw(self, *args, **kwargs):
        """
        Отрисовывает кнопку с анимацией и улучшенной обработкой ошибок.
        
        Args:
            *args: Переменные аргументы.
            **kwargs: Именованные аргументы.
        """
        try:
            # Расчет эффекта масштабирования
            scale = 1.0 + self.scale_effect
            scaled_width = self.width * scale
            scaled_height = self.height * scale
            offset_x = (scaled_width - self.width) / 2
            offset_y = (scaled_height - self.height) / 2
            
            # Основное положение и размеры кнопки
            x = self.x - offset_x
            y = self.y - offset_y
            width = scaled_width
            height = scaled_height
            
            # Цвета с анимацией
            base_border_color = self.border_color
            base_text_color = self.text_color
            
            # Модификаторы для пульсации
            pulse_factor = (math.sin(self.pulse_animation_time) * 0.5 + 0.5) * self.hover_animation_time
            
            # Эффект свечения для границы
            glow_intensity = int(255 * self.glow_effect * 0.6)
            glow_color = (
                min(255, base_border_color[0] + glow_intensity),
                min(255, base_border_color[1] + glow_intensity),
                min(255, base_border_color[2] + glow_intensity),
                base_border_color[3]
            )
            
            # Эффект пульсации для текста
            pulse_text_intensity = int(55 * pulse_factor)
            text_color = (
                min(255, base_text_color[0] + pulse_text_intensity),
                min(255, base_text_color[1] + pulse_text_intensity),
                min(255, base_text_color[2] + pulse_text_intensity),
                base_text_color[3]
            )
            
            # Отрисовка различных элементов с обработкой ошибок
            
            # 1. Рисуем внешнюю рамку с эффектом свечения, если кнопка в фокусе
            try:
                if self.hover_animation_time > 0.1:
                    # Внешнее свечение (сглаженная рамка)
                    glow_border_thickness = int(4 + 2 * self.hover_animation_time)
                    glow_alpha = int(150 * self.hover_animation_time)
                    glow_outline_color = (glow_color[0], glow_color[1], glow_color[2], glow_alpha)
                    
                    # Рисуем более толстую внешнюю рамку для эффекта свечения
                    pr.draw_rectangle_lines(
                        int(x - glow_border_thickness/2), 
                        int(y - glow_border_thickness/2),
                        int(width + glow_border_thickness),
                        int(height + glow_border_thickness),
                        pr.Color(*glow_outline_color)
                    )
            except Exception as e:
                print(f"Ошибка при отрисовке эффекта свечения: {e}")
            
            # 2. Рисуем фон кнопки, если он указан
            try:
                if self.background_color:
                    # Используем hover_color при наведении, или обычный background_color
                    bg_color = self.hover_color if (self.hovered and self.hover_color) else self.background_color
                    
                    # Если кнопка нажата, делаем фон темнее
                    if self.pressed and bg_color:
                        bg_color = (
                            max(0, bg_color[0] - 30),
                            max(0, bg_color[1] - 30),
                            max(0, bg_color[2] - 30),
                            bg_color[3]
                        )
                        
                    pr.draw_rectangle(int(x), int(y), int(width), int(height), pr.Color(*bg_color))
            except Exception as e:
                print(f"Ошибка при отрисовке фона кнопки: {e}")
            
            # 3. Рисуем основную рамку
            try:
                border_color = glow_color if self.hovered else base_border_color
                pr.draw_rectangle_lines(int(x), int(y), int(width), int(height), pr.Color(*border_color))
                
                # Если кнопка нажата и нет фона, рисуем заполнение с низкой прозрачностью
                if self.pressed and not self.background_color:
                    fill_color = (border_color[0], border_color[1], border_color[2], 50)
                    pr.draw_rectangle(int(x), int(y), int(width), int(height), pr.Color(*fill_color))
            except Exception as e:
                print(f"Ошибка при отрисовке рамки кнопки: {e}")
            
            # 4. Рисуем текст
            try:
                text_width = pr.measure_text(self.text, self.font_size)
                text_x = int(x + (width - text_width) / 2)
                text_y = int(y + (height - self.font_size) / 2)
                pr.draw_text(self.text, text_x, text_y, self.font_size, pr.Color(*text_color))
            except Exception as e:
                print(f"Ошибка при отрисовке текста кнопки: {e}")
        
        except Exception as e:
            # Глобальный обработчик ошибок для всего метода draw
            print(f"Критическая ошибка при отрисовке кнопки: {e}")
            
            # В случае критической ошибки, рисуем минимальный вариант кнопки для сохранения интерактивности
            try:
                pr.draw_rectangle_lines(
                    int(self.x), int(self.y), int(self.width), int(self.height),
                    pr.Color(255, 255, 255, 255)
                )
                text_width = pr.measure_text(self.text, self.font_size)
                text_x = int(self.x + (self.width - text_width) / 2)
                text_y = int(self.y + (self.height - self.font_size) / 2)
                pr.draw_text(self.text, text_x, text_y, self.font_size, pr.Color(255, 255, 255, 255))
            except Exception as e:
                print(f"Невозможно отрисовать даже базовую версию кнопки: {e}")
