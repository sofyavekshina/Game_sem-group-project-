"""
Модуль меню настроек игры.
"""
import pyray as pr
from ui.abstract_ui import UIContainer
from ui.buttons import Button
from ui.sound_manager import SoundManager
from baselogic.math import Vector2
from baselogic.scene import Scene, GameObjectList
import random
import math

class Slider:
    """
    Класс для ползунка настроек.
    """
    def __init__(self, x: int, y: int, width: int, height: int, min_value: float = 0.0, max_value: float = 1.0, 
                 value: float = 0.5, on_change=None, label: str = "", label_font_size: int = 20):
        """
        Инициализирует ползунок.
        
        Args:
            x (int): X-координата верхнего левого угла ползунка.
            y (int): Y-координата верхнего левого угла ползунка.
            width (int): Ширина ползунка.
            height (int): Высота ползунка.
            min_value (float): Минимальное значение ползунка. По умолчанию 0.0.
            max_value (float): Максимальное значение ползунка. По умолчанию 1.0.
            value (float): Текущее значение ползунка. По умолчанию 0.5.
            on_change (callable, optional): Функция обратного вызова при изменении значения ползунка.
            label (str): Текстовая метка ползунка.
            label_font_size (int): Размер шрифта для метки.
        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.min_value = min_value
        self.max_value = max_value
        self._value = value
        self.on_change = on_change
        self.label = label
        self.label_font_size = label_font_size
        
        self.handle_radius = height // 2
        self.handle_x = self._value_to_position(value)
        self.dragging = False
        self.animation_time = 0
        
        # Дополнительные визуальные эффекты
        self.hovered = False
        self.active_color = (230, 230, 230, 255)
        self.inactive_color = (150, 150, 150, 255)
        self.slider_color = (100, 100, 250, 255)
        self.background_color = (50, 50, 50, 150)
    
    @property
    def value(self):
        """
        Получает текущее значение ползунка.
        """
        return self._value
    
    @value.setter
    def value(self, new_value):
        """
        Устанавливает значение ползунка.
        """
        old_value = self._value
        self._value = max(self.min_value, min(self.max_value, new_value))
        
        # Обновляем положение ручки
        self.handle_x = self._value_to_position(self._value)
        
        # Вызываем обратный вызов, если значение изменилось
        if self.on_change and old_value != self._value:
            self.on_change(self._value)
    
    def _value_to_position(self, value):
        """
        Преобразует значение ползунка в позицию на экране.
        """
        range_width = self.width - 2 * self.handle_radius
        normalized_value = (value - self.min_value) / (self.max_value - self.min_value)
        return self.x + self.handle_radius + normalized_value * range_width
    
    def _position_to_value(self, position):
        """
        Преобразует позицию на экране в значение ползунка.
        """
        range_width = self.width - 2 * self.handle_radius
        normalized_position = (position - (self.x + self.handle_radius)) / range_width
        return self.min_value + normalized_position * (self.max_value - self.min_value)
    
    def contains_point(self, pos: Vector2) -> bool:
        """
        Проверяет, содержит ли ползунок данную точку.
        
        Args:
            pos (Vector2): Позиция точки.
            
        Returns:
            bool: True если точка находится внутри ползунка, False в противном случае.
        """
        # Проверяем, находится ли точка внутри прямоугольника ползунка
        if (self.x <= pos.x <= self.x + self.width and 
            self.y - self.handle_radius <= pos.y <= self.y + self.handle_radius):
            return True
        
        # Проверяем, находится ли точка внутри круга ручки
        dx = pos.x - self.handle_x
        dy = pos.y - self.y
        if dx * dx + dy * dy <= self.handle_radius * self.handle_radius:
            return True
        
        return False
    
    def on_click(self, pos: Vector2) -> bool:
        """
        Обрабатывает клик по ползунку.
        
        Args:
            pos (Vector2): Позиция клика.
            
        Returns:
            bool: True если клик был обработан, False в противном случае.
        """
        if self.contains_point(pos):
            self.dragging = True
            self.value = self._position_to_value(pos.x)
            return True
        return False
    
    def on_drag(self, pos: Vector2):
        """
        Обрабатывает перетаскивание ползунка.
        
        Args:
            pos (Vector2): Текущая позиция мыши.
        """
        if self.dragging:
            self.value = self._position_to_value(pos.x)
    
    def on_release(self):
        """
        Обрабатывает отпускание мыши.
        """
        self.dragging = False
    
    def update(self, mouse_pos: Vector2):
        """
        Обновляет состояние ползунка.
        
        Args:
            mouse_pos (Vector2): Текущая позиция мыши.
        """
        # Проверяем, находится ли курсор над ползунком
        old_hovered = self.hovered
        self.hovered = self.contains_point(mouse_pos)
        
        # Если зажата кнопка мыши и мы начали с ползунка, обрабатываем перетаскивание
        if self.dragging:
            self.on_drag(mouse_pos)
            
            # Проверяем, отпущена ли кнопка мыши
            if not pr.is_mouse_button_down(pr.MOUSE_LEFT_BUTTON):
                self.on_release()
        
        # Обновляем анимацию
        delta_time = pr.get_frame_time()
        self.animation_time += delta_time
    
    def draw(self):
        """
        Отрисовывает ползунок.
        """
        # Рисуем фон ползунка (трек)
        pr.draw_rectangle(
            self.x, self.y - self.height // 4, 
            self.width, self.height // 2, 
            pr.Color(*self.background_color)
        )
        
        # Рисуем заполненную часть ползунка
        filled_width = int(self.handle_x - self.x)
        slider_color = self.slider_color
        
        # Если ползунок в фокусе или перетаскивается, делаем его ярче
        if self.hovered or self.dragging:
            brightness = 50
            slider_color = (
                min(255, slider_color[0] + brightness),
                min(255, slider_color[1] + brightness),
                min(255, slider_color[2] + brightness),
                slider_color[3]
            )
        
        pr.draw_rectangle(
            self.x, self.y - self.height // 4, 
            filled_width, self.height // 2, 
            pr.Color(*slider_color)
        )
        
        # Рисуем ручку ползунка
        handle_color = self.active_color if self.hovered or self.dragging else self.inactive_color
        
        # Пульсация для ручки при перетаскивании
        pulse_factor = 0
        if self.dragging:
            pulse_factor = 0.2 * abs(math.sin(self.animation_time * 5))
        
        # Увеличиваем размер ручки при наведении или перетаскивании
        handle_radius = self.handle_radius * (1.0 + (0.2 if self.hovered else 0) + pulse_factor)
        
        pr.draw_circle(
            int(self.handle_x), int(self.y), 
            handle_radius, 
            pr.Color(*handle_color)
        )
        
        # Рисуем метку
        if self.label:
            label_x = self.x
            label_y = self.y - self.handle_radius * 2 - 10
            
            pr.draw_text(
                self.label, 
                label_x, label_y, 
                self.label_font_size, 
                pr.WHITE
            )
            
            # Рисуем текущее значение справа
            value_text = f"{int(self._value * 100)}%"
            value_width = pr.measure_text(value_text, self.label_font_size)
            value_x = self.x + self.width - value_width
            
            pr.draw_text(
                value_text, 
                value_x, label_y, 
                self.label_font_size, 
                pr.WHITE
            )

class Toggle:
    """
    Класс для переключателя (вкл/выкл).
    """
    def __init__(self, x: int, y: int, width: int, height: int, value: bool = True, 
                on_change=None, label: str = "", label_font_size: int = 20):
        """
        Инициализирует переключатель.
        
        Args:
            x (int): X-координата верхнего левого угла переключателя.
            y (int): Y-координата верхнего левого угла переключателя.
            width (int): Ширина переключателя.
            height (int): Высота переключателя.
            value (bool): Текущее значение переключателя (True - включено, False - выключено).
            on_change (callable, optional): Функция обратного вызова при изменении значения.
            label (str): Текстовая метка переключателя.
            label_font_size (int): Размер шрифта для метки.
        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self._value = value
        self.on_change = on_change
        self.label = label
        self.label_font_size = label_font_size
        
        self.animation_time = 0
        self.animation_duration = 0.2  # секунды
        self.animation_progress = 1.0 if value else 0.0
        self.animating = False
        
        # Визуальные эффекты
        self.hovered = False
        self.on_color = (100, 200, 100, 255)  # зеленый для "включено"
        self.off_color = (200, 100, 100, 255)  # красный для "выключено"
        self.background_color = (50, 50, 50, 150)
        self.handle_color = (230, 230, 230, 255)
    
    @property
    def value(self):
        """
        Получает текущее значение переключателя.
        """
        return self._value
    
    @value.setter
    def value(self, new_value):
        """
        Устанавливает значение переключателя.
        """
        if self._value != new_value:
            self._value = new_value
            self.animating = True
            self.animation_time = 0
            
            # Вызываем обратный вызов при изменении
            if self.on_change:
                self.on_change(self._value)
    
    def contains_point(self, pos: Vector2) -> bool:
        """
        Проверяет, содержит ли переключатель данную точку.
        
        Args:
            pos (Vector2): Позиция точки.
            
        Returns:
            bool: True если точка находится внутри переключателя, False в противном случае.
        """
        return (self.x <= pos.x <= self.x + self.width and 
                self.y <= pos.y <= self.y + self.height)
    
    def on_click(self, pos: Vector2) -> bool:
        """
        Обрабатывает клик по переключателю.
        
        Args:
            pos (Vector2): Позиция клика.
            
        Returns:
            bool: True если клик был обработан, False в противном случае.
        """
        if self.contains_point(pos):
            self.value = not self._value
            return True
        return False
    
    def update(self, mouse_pos: Vector2):
        """
        Обновляет состояние переключателя.
        
        Args:
            mouse_pos (Vector2): Текущая позиция мыши.
        """
        # Проверяем, находится ли курсор над переключателем
        self.hovered = self.contains_point(mouse_pos)
        
        # Обновляем анимацию
        delta_time = pr.get_frame_time()
        
        if self.animating:
            self.animation_time += delta_time
            
            if self._value:
                self.animation_progress = min(1.0, self.animation_time / self.animation_duration)
            else:
                self.animation_progress = max(0.0, 1.0 - self.animation_time / self.animation_duration)
            
            if (self._value and self.animation_progress >= 1.0) or (not self._value and self.animation_progress <= 0.0):
                self.animating = False
    
    def draw(self):
        """
        Отрисовывает переключатель.
        """
        # Рисуем фон переключателя
        pr.draw_rectangle_rounded(
            pr.Rectangle(self.x, self.y, self.width, self.height),
            0.5,  # закругление
            10,   # сегменты для закругления
            pr.Color(*self.background_color)
        )
        
        # Рисуем заполнение в зависимости от состояния и анимации
        fill_color = (
            int(self.off_color[0] * (1 - self.animation_progress) + self.on_color[0] * self.animation_progress),
            int(self.off_color[1] * (1 - self.animation_progress) + self.on_color[1] * self.animation_progress),
            int(self.off_color[2] * (1 - self.animation_progress) + self.on_color[2] * self.animation_progress),
            int(self.off_color[3] * (1 - self.animation_progress) + self.on_color[3] * self.animation_progress)
        )
        
        # Если навели мышку, делаем ярче
        if self.hovered:
            brightness = 30
            fill_color = (
                min(255, fill_color[0] + brightness),
                min(255, fill_color[1] + brightness),
                min(255, fill_color[2] + brightness),
                fill_color[3]
            )
        
        pr.draw_rectangle_rounded(
            pr.Rectangle(self.x, self.y, self.width, self.height),
            0.5,
            10,
            pr.Color(*fill_color)
        )
        
        # Рисуем ручку переключателя
        handle_padding = self.height * 0.2
        handle_size = self.height - 2 * handle_padding
        handle_x = self.x + handle_padding + (self.width - handle_size - 2 * handle_padding) * self.animation_progress
        
        pr.draw_rectangle_rounded(
            pr.Rectangle(handle_x, self.y + handle_padding, handle_size, handle_size),
            0.5,
            10,
            pr.Color(*self.handle_color)
        )
        
        # Рисуем метку
        if self.label:
            label_x = self.x + self.width + 10
            label_y = self.y + (self.height - self.label_font_size) // 2
            
            pr.draw_text(
                self.label, 
                label_x, label_y, 
                self.label_font_size, 
                pr.WHITE
            )

class SettingsMenu(UIContainer):
    """
    Меню настроек игры.
    """
    def __init__(self, screen_width: int, screen_height: int, sound_manager=None, on_back=None):
        """
        Инициализирует меню настроек.
        
        Args:
            screen_width (int): Ширина экрана.
            screen_height (int): Высота экрана.
            sound_manager (SoundManager, optional): Менеджер звука. По умолчанию None.
            on_back (callable, optional): Функция для возврата в предыдущее меню. По умолчанию None.
        """
        super().__init__()
        
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.sound_manager = sound_manager
        self.on_back = on_back
        
        # Инициализируем сцену для UI элементов
        self.scene = Scene()
        self.scene.uiobjects = GameObjectList()
        
        # Загружаем текущие настройки
        settings = {
            "sound_volume": 0.7,
            "music_volume": 0.5,
            "master_volume": 0.8,
            "sounds_enabled": True,
            "music_enabled": True
        }
        
        if self.sound_manager:
            try:
                settings = self.sound_manager.get_settings()
            except Exception as e:
                print(f"Не удалось загрузить настройки звука: {e}")
        
        # Заголовок меню
        self.title = {
            "text": "Настройки",
            "x": 0,
            "y": 30,
            "font_size": 40,
            "color": (255, 255, 255, 255),
            "animation_time": 0,
            "glow_factor": 0
        }
        
        self.title["x"] = (screen_width - pr.measure_text(self.title["text"], self.title["font_size"])) // 2
        
        # Создаем элементы управления настройками
        controls_width = 400
        controls_height = 40
        controls_x = (screen_width - controls_width) // 2
        controls_start_y = 150
        controls_spacing = 80
        
        # Ползунок громкости звуков
        self.sound_volume_slider = Slider(
            controls_x, controls_start_y,
            controls_width, controls_height,
            0.0, 1.0, settings["sound_volume"],
            self.on_sound_volume_change,
            "Громкость звуков"
        )
        
        # Ползунок громкости музыки
        self.music_volume_slider = Slider(
            controls_x, controls_start_y + controls_spacing,
            controls_width, controls_height,
            0.0, 1.0, settings["music_volume"],
            self.on_music_volume_change,
            "Громкость музыки"
        )
        
        # Ползунок общей громкости
        self.master_volume_slider = Slider(
            controls_x, controls_start_y + 2 * controls_spacing,
            controls_width, controls_height,
            0.0, 1.0, settings["master_volume"],
            self.on_master_volume_change,
            "Общая громкость"
        )
        
        # Переключатели для звуков и музыки
        toggle_width = 60
        toggle_height = 30
        toggle_x = controls_x
        toggle_y = controls_start_y + 3 * controls_spacing
        
        # Переключатель для звуков
        self.sound_toggle = Toggle(
            toggle_x, toggle_y,
            toggle_width, toggle_height,
            settings.get("sounds_enabled", True),
            self.on_sound_toggle,
            "Включить звуки"
        )
        
        # Переключатель для музыки
        self.music_toggle = Toggle(
            toggle_x, toggle_y + controls_spacing,
            toggle_width, toggle_height,
            settings.get("music_enabled", True),
            self.on_music_toggle,
            "Включить музыку"
        )
        
        # Настраиваем параметры кнопок
        button_width = 250
        button_height = 50
        button_font_size = 24
        buttons_y = toggle_y + 2 * controls_spacing
        
        # Рассчитываем позиции для кнопок внизу экрана
        back_button_x = screen_width // 2 - button_width - 20  # Смещаем влево от центра
        reset_button_x = screen_width // 2 + 20  # Смещаем вправо от центра
        
        # Кнопка "Назад"
        back_button = Button(
            back_button_x,
            buttons_y,
            button_width, button_height,
            "« НАЗАД", button_font_size,
            on_back,
            background_color=(40, 40, 80, 220),  # Делаем фон более заметным
            hover_color=(60, 60, 120, 250)
        )
        
        # Кнопка "Сбросить настройки" (справа от кнопки "Назад")
        reset_button = Button(
            reset_button_x,
            buttons_y,
            button_width, button_height,
            "Сбросить настройки", button_font_size,
            self.reset_settings,
            background_color=(80, 40, 40, 220),  # Слегка другой цвет, чтобы выделить
            hover_color=(120, 60, 60, 250)
        )
        
        # Добавляем кнопки как в контейнер UI, так и в сцену
        self._add_button_with_gameobject(back_button, "back_button", 10)
        self._add_button_with_gameobject(reset_button, "reset_button", 10)
        
        # Звезды на фоне (аналогично другим меню)
        self.stars = []
        for _ in range(50):
            self.stars.append({
                "x": random.randint(0, screen_width),
                "y": random.randint(0, screen_height),
                "size": random.uniform(1, 2),
                "speed": random.uniform(5, 15),
                "brightness": random.uniform(0.3, 0.7)
            })
    
    def on_sound_volume_change(self, value):
        """
        Обработчик изменения громкости звуков.
        
        Args:
            value (float): Новое значение громкости.
        """
        if self.sound_manager:
            try:
                self.sound_manager.set_sound_volume(value)
            except Exception as e:
                print(f"Ошибка при изменении громкости звуков: {e}")
    
    def on_music_volume_change(self, value):
        """
        Обработчик изменения громкости музыки.
        
        Args:
            value (float): Новое значение громкости.
        """
        if self.sound_manager:
            try:
                self.sound_manager.set_music_volume(value)
            except Exception as e:
                print(f"Ошибка при изменении громкости музыки: {e}")
    
    def on_master_volume_change(self, value):
        """
        Обработчик изменения общей громкости.
        
        Args:
            value (float): Новое значение громкости.
        """
        if self.sound_manager:
            try:
                self.sound_manager.set_master_volume(value)
            except Exception as e:
                print(f"Ошибка при изменении общей громкости: {e}")
    
    def on_sound_toggle(self, value):
        """
        Обработчик переключения звуков.
        
        Args:
            value (bool): Новое состояние (True - включено, False - выключено).
        """
        if self.sound_manager:
            try:
                self.sound_manager.toggle_sound(value)
            except Exception as e:
                print(f"Ошибка при переключении звуков: {e}")
    
    def on_music_toggle(self, value):
        """
        Обработчик переключения музыки.
        
        Args:
            value (bool): Новое состояние (True - включено, False - выключено).
        """
        if self.sound_manager:
            try:
                self.sound_manager.toggle_music(value)
            except Exception as e:
                print(f"Ошибка при переключении музыки: {e}")
    
    def _add_button_with_gameobject(self, button, name, z_index):
        """
        Добавляет кнопку как в стандартный список элементов, так и в GameObjectList сцены.
        
        Args:
            button (Button): Кнопка для добавления.
            name (str): Имя для GameObjectа кнопки.
            z_index (int): Z-индекс для GameObject.
        """
        # Добавляем в обычный список UI элементов
        self.add_element(button)
        
        # Преобразуем в GameObject и добавляем в сцену
        try:
            # Создаем GameObject с коллайдером из кнопки
            game_obj = button.to_game_object(z_index=z_index, name=name, create_collider=True)
            
            # Добавляем в список UI-объектов сцены
            self.scene.uiobjects.add(game_obj)
            
            # Добавляем тег для поиска
            game_obj.add_tag("button")
            
            # Безопасное добавление связи с UI элементом
            game_obj.__dict__['ui_element'] = button
        except Exception as e:
            print(f"Ошибка при добавлении кнопки {name} в сцену: {e}")
        
    def reset_settings(self):
        """
        Сбрасывает настройки звука на значения по умолчанию.
        Метод содержит обработку ошибок для сохранения стабильности работы.
        """
        try:
            # Безопасно сбрасываем настройки
            if hasattr(self, 'sound_manager') and self.sound_manager is not None:
                self.sound_manager.reset_settings()
                
                # Обновляем элементы управления
                settings = self.sound_manager.get_settings()
                
                # Безопасно обновляем значения ползунков с проверкой на наличие атрибутов
                if hasattr(self, 'sound_volume_slider') and self.sound_volume_slider is not None:
                    self.sound_volume_slider.value = settings.get("sound_volume", 0.7)
                
                if hasattr(self, 'music_volume_slider') and self.music_volume_slider is not None:
                    self.music_volume_slider.value = settings.get("music_volume", 0.5)
                
                if hasattr(self, 'master_volume_slider') and self.master_volume_slider is not None:
                    self.master_volume_slider.value = settings.get("master_volume", 1.0)
                
                if hasattr(self, 'sound_toggle') and self.sound_toggle is not None:
                    self.sound_toggle.value = settings.get("sounds_enabled", True)
                
                if hasattr(self, 'music_toggle') and self.music_toggle is not None:
                    self.music_toggle.value = settings.get("music_enabled", True)
                
                print("Настройки успешно сброшены")
            else:
                print("Предупреждение: Менеджер звука не инициализирован, сброс настроек невозможен")
        except Exception as e:
            print(f"Ошибка при сбросе настроек звука: {e}")
    
    def on_click(self, pos: Vector2) -> bool:
        """
        Обрабатывает клик по элементам меню.
        
        Args:
            pos (Vector2): Позиция клика.
            
        Returns:
            bool: True если клик был обработан, False в противном случае.
        """
        # Проверяем клик на ползунках и переключателях с безопасными проверками
        try:
            if hasattr(self, 'sound_volume_slider') and self.sound_volume_slider is not None and callable(getattr(self.sound_volume_slider, 'on_click', None)):
                if self.sound_volume_slider.on_click(pos):
                    return True
            
            if hasattr(self, 'music_volume_slider') and self.music_volume_slider is not None and callable(getattr(self.music_volume_slider, 'on_click', None)):
                if self.music_volume_slider.on_click(pos):
                    return True
            
            if hasattr(self, 'master_volume_slider') and self.master_volume_slider is not None and callable(getattr(self.master_volume_slider, 'on_click', None)):
                if self.master_volume_slider.on_click(pos):
                    return True
            
            if hasattr(self, 'sound_toggle') and self.sound_toggle is not None and callable(getattr(self.sound_toggle, 'on_click', None)):
                if self.sound_toggle.on_click(pos):
                    return True
            
            if hasattr(self, 'music_toggle') and self.music_toggle is not None and callable(getattr(self.music_toggle, 'on_click', None)):
                if self.music_toggle.on_click(pos):
                    return True
        except Exception as e:
            # Логируем ошибку, но не прерываем выполнение, чтобы проверить другие элементы
            print(f"Ошибка при проверке клика на ползунках и переключателях: {e}")
        
        # Используем сцену для оптимизированной проверки клика по элементам
        # Проходим по Z-индексам в порядке убывания (элементы с более высоким Z-индексом обрабатываются первыми)
        for i in reversed(self.scene.uiobjects.z_index_sorted):
            obj = self.scene.uiobjects[i]
            if not obj.is_active:
                continue
                
            # Проверяем коллизию с объектом и вызываем его обработчик клика
            try:
                in_bounds = False
                if obj.collider and hasattr(obj.collider, 'contains_point'):
                    in_bounds = obj.collider.contains_point(pos)
                else:
                    # Как запасной вариант, используем метод in_bound
                    in_bounds = obj.in_bound(pos)
                    
                if in_bounds and hasattr(obj, 'ui_element'):
                    ui_element = obj.ui_element
                    if ui_element is not None and hasattr(ui_element, 'on_click') and callable(ui_element.on_click):
                        if ui_element.on_click(pos):
                            return True
            except (AttributeError, TypeError) as e:
                # В случае ошибки просто продолжаем проверку следующего объекта
                pass
                    
        # Если ничего не сработало, проверяем стандартные элементы (обратная совместимость)
        for element in self.elements:
            if hasattr(element, 'on_click') and element.on_click(pos):
                return True
                
        return False
    
    def update(self, mouse_pos: Vector2):
        """
        Обновляет состояние всех элементов меню.
        
        Args:
            mouse_pos (Vector2): Текущая позиция мыши.
        """
        # Обновляем объекты сцены
        try:
            for i in self.scene.uiobjects.z_index_sorted:
                obj = self.scene.uiobjects[i]
                if not obj.is_active:
                    continue
                    
                # Безопасно получаем ui_element
                ui_element = None
                if hasattr(obj, 'ui_element'):
                    ui_element = obj.ui_element
                
                # Безопасно вызываем update, если он существует
                if ui_element is not None and hasattr(ui_element, 'update') and callable(ui_element.update):
                    ui_element.update(mouse_pos)
        except (KeyError, AttributeError, TypeError) as e:
            print(f"Ошибка при обновлении элементов интерфейса: {e}")
        
        # Обновляем ползунки и переключатели с проверкой на None
        try:
            if hasattr(self, 'sound_volume_slider') and self.sound_volume_slider is not None:
                self.sound_volume_slider.update(mouse_pos)
            if hasattr(self, 'music_volume_slider') and self.music_volume_slider is not None:
                self.music_volume_slider.update(mouse_pos)
            if hasattr(self, 'master_volume_slider') and self.master_volume_slider is not None:
                self.master_volume_slider.update(mouse_pos)
            if hasattr(self, 'sound_toggle') and self.sound_toggle is not None:
                self.sound_toggle.update(mouse_pos)
            if hasattr(self, 'music_toggle') and self.music_toggle is not None:
                self.music_toggle.update(mouse_pos)
        except Exception as e:
            print(f"Ошибка при обновлении элементов управления: {e}")
        
        # Обновляем и стандартные элементы для обратной совместимости
        if hasattr(self, 'elements') and self.elements:
            for element in self.elements:
                try:
                    if hasattr(element, 'update') and callable(getattr(element, 'update', None)):
                        element.update(mouse_pos)
                except Exception as e:
                    # Продолжаем работу при ошибке отдельного элемента
                    print(f"Ошибка при обновлении элемента: {e}")
        
        # Обновляем анимацию заголовка с защитой от ошибок
        try:
            delta_time = pr.get_frame_time()
            
            # Безопасное обновление заголовка с проверкой наличия ключей
            if isinstance(self.title, dict):
                # Безопасно обновляем время анимации
                if "animation_time" in self.title:
                    self.title["animation_time"] += delta_time
                
                # Обновляем фактор свечения с безопасным расчётом
                self.title["glow_factor"] = (1.0 + 0.2 * random.random() + 
                                           0.3 * abs(random.random() - 0.5))
            
            # Безопасное обновление звезд на фоне
            if hasattr(self, 'stars') and self.stars:
                for star in self.stars:
                    try:
                        # Получаем значения с безопасными значениями по умолчанию
                        y = star.get("y", 0)
                        speed = star.get("speed", 30)
                        
                        # Обновляем положение звезды
                        star["y"] = y + speed * delta_time
                        
                        # Если звезда вышла за границы экрана, перемещаем её наверх
                        if star["y"] > getattr(self, "screen_height", 600):
                            star["y"] = 0
                            star["x"] = random.randint(0, getattr(self, "screen_width", 800))
                    except (TypeError, KeyError, AttributeError) as e:
                        # В случае ошибки инициализируем звезду заново
                        star.update({
                            "x": random.randint(0, getattr(self, "screen_width", 800)),
                            "y": random.randint(0, getattr(self, "screen_height", 600)),
                            "size": random.uniform(0.5, 2.0),
                            "brightness": random.uniform(0.3, 1.0),
                            "speed": random.uniform(20, 100)
                        })
        except Exception as e:
            # В случае критической ошибки просто пропускаем обновление анимации
            print(f"Ошибка при обновлении анимации: {e}")
    
    def draw(self, *args, **kwargs):
        """
        Отрисовывает меню настроек.
        
        Args:
            *args: Переменные аргументы.
            **kwargs: Именованные аргументы.
        """
        try:
            # Рисуем черный фон
            pr.clear_background(pr.BLACK)
            
            # Рисуем "звезды" на фоне
            for star in self.stars:
                try:
                    brightness = int(255 * star.get("brightness", 0.5))
                    pr.draw_circle(
                        int(star.get("x", 0)), 
                        int(star.get("y", 0)), 
                        star.get("size", 1.0), 
                        pr.Color(brightness, brightness, brightness, brightness)
                    )
                except (TypeError, ValueError, AttributeError) as e:
                    # Пропускаем звезду при ошибке
                    continue
            
            # Рисуем заголовок с эффектом свечения
            try:
                title_glow = int(35 * self.title.get("glow_factor", 1.0))
                base_color = self.title.get("color", (255, 255, 255, 255))
                title_color = (
                    min(255, base_color[0] + title_glow),
                    min(255, base_color[1] + title_glow),
                    min(255, base_color[2] + title_glow),
                    base_color[3] if len(base_color) > 3 else 255
                )
                
                pr.draw_text(
                    self.title.get("text", "НАСТРОЙКИ"),
                    self.title.get("x", 10),
                    self.title.get("y", 10),
                    self.title.get("font_size", 20),
                    pr.Color(*title_color)
                )
            except (TypeError, ValueError, IndexError) as e:
                # В случае ошибки рисуем стандартный заголовок
                pr.draw_text("НАСТРОЙКИ", 10, 10, 20, pr.WHITE)
            
            # Рисуем ползунки и переключатели с проверкой на None
            try:
                if hasattr(self, 'sound_volume_slider') and self.sound_volume_slider is not None:
                    self.sound_volume_slider.draw()
                if hasattr(self, 'music_volume_slider') and self.music_volume_slider is not None:
                    self.music_volume_slider.draw()
                if hasattr(self, 'master_volume_slider') and self.master_volume_slider is not None:
                    self.master_volume_slider.draw()
                if hasattr(self, 'sound_toggle') and self.sound_toggle is not None:
                    self.sound_toggle.draw()
                if hasattr(self, 'music_toggle') and self.music_toggle is not None:
                    self.music_toggle.draw()
            except Exception as e:
                # В случае ошибки выводим сообщение для отладки
                pr.draw_text(f"Ошибка отрисовки элементов управления: {str(e)[:30]}", 10, 40, 14, pr.RED)
            
            # Рисуем элементы контейнера (кнопки) - обратная совместимость
            try:
                super().draw(*args, **kwargs)
            except Exception as e:
                pr.draw_text(f"Ошибка отрисовки элементов контейнера: {str(e)[:30]}", 10, 60, 14, pr.RED)
                
            # При необходимости можно отрисовать сцену для отладки
            # self.scene.draw()
        except Exception as e:
            # Глобальная обработка ошибок для обеспечения стабильности UI
            pr.draw_rectangle(0, 0, 800, 80, pr.Color(0, 0, 0, 200))
            pr.draw_text(f"Ошибка отрисовки меню настроек: {str(e)[:40]}", 10, 10, 16, pr.RED)
            pr.draw_text("Попробуйте вернуться в главное меню", 10, 30, 14, pr.WHITE)