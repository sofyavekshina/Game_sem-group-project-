import pyray as pr
from ui.abstract_ui import UIContainer
from ui.buttons import Button
from ui.particle_system import ParticleSystem
from baselogic.math import Vector2
from baselogic.scene import Scene, GameObjectList
import sys
import math
import random

class MainMenu(UIContainer):
    """
    Главное меню игры Star MSHP с анимированным заголовком и частицами.
    """
    
    def __init__(self, screen_width: int, screen_height: int, on_start_game=None, on_continue_game=None, on_settings=None):
        """
        Инициализирует главное меню.
        
        Args:
            screen_width (int): Ширина экрана.
            screen_height (int): Высота экрана.
            on_start_game (callable, optional): Функция для запуска новой игры. По умолчанию None.
            on_continue_game (callable, optional): Функция для продолжения игры. По умолчанию None.
            on_settings (callable, optional): Функция для открытия настроек. По умолчанию None.
        """
        super().__init__()
        
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # Создаем сцену для хранения UI объектов
        self.scene = Scene(name="main_menu_scene")
        
        # Устанавливаем размер контейнера
        self.width = screen_width
        self.height = screen_height
        
        # Позиция и размеры для заголовка и кнопок
        title_font_size = 60
        title_text = "STARMSHP"
        
        # Используем FontManager, если доступен
        try:
            from managers.fonts import FontManager
            font_manager = FontManager()
            # Для стандартного шрифта можно использовать пустую строку или путь к шрифту
            font_path = ""  # Можно заменить на путь к конкретному шрифту
            # Загружаем шрифт и получаем его метрики
            font = font_manager.load(font_path, title_font_size)
            # Если не удалось использовать FontManager, используем стандартный метод
            title_width = pr.measure_text(title_text, title_font_size)
        except (ImportError, AttributeError):
            # В случае ошибки используем стандартный метод
            title_width = pr.measure_text(title_text, title_font_size)
            
        title_x = (screen_width - title_width) // 2
        title_y = screen_height // 5
        
        button_width = 300
        button_height = 50
        button_x = (screen_width - button_width) // 2
        button_start_y = screen_height // 2
        button_spacing = 70
        button_font_size = 24
        
        # Заголовок не является интерактивным элементом, поэтому сохраняем его отдельно
        self.title = {
            "text": title_text,
            "x": title_x,
            "y": title_y,
            "font_size": title_font_size,
            "color": (255, 255, 255, 255),
            "animation_time": 0,  # время для анимации
            "letter_offsets": [0] * len(title_text),  # смещения для каждой буквы
            "letter_colors": [(255, 255, 255, 255)] * len(title_text)  # цвета для каждой буквы
        }
        
        # Создаем системы частиц для эффекта за заголовком
        self.title_particle_systems = []
        
        # Улучшенная цветовая гамма для частиц в космическом стиле
        particle_colors = [
            (120, 140, 255, 220),  # ярко-синие частицы
            (180, 200, 255, 200),  # голубые частицы
            (255, 255, 255, 180),  # белые частицы
            (100, 120, 220, 190),  # темно-синие частицы
            (150, 170, 255, 210),  # лавандовые частицы
        ]
        
        # Распределяем системы частиц более равномерно вдоль заголовка
        title_width_plus_margin = title_width * 1.2  # Добавляем небольшой запас по краям
        
        # Создаем более плотные системы частиц вдоль заголовка
        for i in range(7):  # Увеличиваем количество источников частиц
            # Равномерно распределяем от начала до конца заголовка
            progress = i / 6.0  # от 0 до 1
            x_pos = title_x - 20 + (title_width_plus_margin * progress)
            
            # Небольшое случайное отклонение для более естественного эффекта
            y_offset = random.uniform(-5, 5)
            
            # Создаем систему частиц с улучшенными параметрами
            particle_system = ParticleSystem(
                Vector2(x_pos, title_y + title_font_size / 2 + y_offset),
                particle_colors,
                2.5,  # Немного увеличиваем частоту частиц для лучшего эффекта
                4.0,  # Увеличиваем время жизни частиц для более заметного следа
                min_speed=15.0,  # Минимальная скорость частиц
                max_speed=30.0,  # Максимальная скорость частиц
                direction=Vector2(0, -1),  # Движение вверх
                spread_angle=30  # Угол разброса в градусах
            )
            self.title_particle_systems.append(particle_system)
        
        # Создаем кнопки меню
        start_button = Button(
            button_x, button_start_y, 
            button_width, button_height, 
            "Начать игру", button_font_size, 
            on_start_game
        )
        
        continue_button = Button(
            button_x, button_start_y + button_spacing, 
            button_width, button_height, 
            "Продолжить игру", button_font_size, 
            on_continue_game
        )
        
        settings_button = Button(
            button_x, button_start_y + 2 * button_spacing, 
            button_width, button_height, 
            "Настройки", button_font_size, 
            on_settings
        )
        
        quit_button = Button(
            button_x, button_start_y + 3 * button_spacing, 
            button_width, button_height, 
            "Выход", button_font_size, 
            self.quit_game
        )
        
        # Добавляем кнопки в контейнер и в сцену
        self._add_button_with_gameobject(start_button, "start_button", 10)
        self._add_button_with_gameobject(continue_button, "continue_button", 20)
        self._add_button_with_gameobject(settings_button, "settings_button", 30)
        self._add_button_with_gameobject(quit_button, "exit_button", 40)
        
        # Фон с "звездами"
        self.stars = []
        for _ in range(100):
            self.stars.append({
                "x": random.randint(0, screen_width),
                "y": random.randint(0, screen_height),
                "size": random.uniform(1, 3),
                "speed": random.uniform(10, 30),
                "brightness": random.uniform(0.3, 1.0)
            })
            
        # Инициализация анимации заголовка
        self._init_title_animation()
    
    def _add_button_with_gameobject(self, button, name, z_index):
        """
        Добавляет кнопку как в стандартный список элементов, так и в GameObjectList сцены.
        
        Args:
            button (Button): Кнопка для добавления.
            name (str): Имя для GameObjectа кнопки.
            z_index (int): Z-индекс для GameObject.
        """
        # Добавляем в стандартный список UI элементов
        self.add_element(button)
        
        # Создаем GameObject из кнопки и добавляем в сцену
        try:
            # Создаем GameObject с коллайдером из кнопки
            button_obj = button.to_game_object(z_index=z_index, name=name, create_collider=True)
            
            # Добавляем в список UI-объектов сцены
            self.scene.uiobjects.add(button_obj, do_copy=False)
            
            # Добавляем тег для поиска
            button_obj.add_tag("button")
            
            # Безопасное добавление связи с UI элементом
            button_obj.__dict__['ui_element'] = button
        except Exception as e:
            print(f"Ошибка при добавлении кнопки {name} в сцену: {e}")
            
    def _init_title_animation(self):
        """
        Инициализирует анимацию заголовка.
        """
        # Инициализируем смещения для каждой буквы
        for i in range(len(self.title["text"])):
            # Разные частоты для разных букв для более интересного эффекта
            self.title["letter_offsets"][i] = random.uniform(0, 2 * math.pi)
    
    def quit_game(self):
        """
        Выход из игры.
        """
        sys.exit(0)
    
    def on_click(self, pos: Vector2) -> bool:
        """
        Обрабатывает клик для всех UI элементов в меню.
        Использует GameObjectList для оптимизации поиска кликнутых элементов.
        
        Args:
            pos (Vector2): Позиция клика.
            
        Returns:
            bool: True если клик был обработан, False в противном случае.
        """
        # Сначала проверяем с помощью оптимизированного поиска по сцене
        # Проходим объекты в порядке убывания z-индекса (сверху вниз)
        sorted_indices = list(reversed(self.scene.uiobjects.z_index_sorted))
        for idx in sorted_indices:
            # Получаем соответствующий объект, используя индекс из отсортированного списка
            obj = self.scene.uiobjects.objects[idx]
            # Проверяем, что объект активен и имеет UI-элемент
            if obj.is_active and hasattr(obj, 'ui_element'):
                # Проверяем коллайдер
                in_bounds = False
                if obj.collider:
                    # Используем функцию check_collision из модуля colliders
                    from baselogic.colliders import check_collision_force
                    # Создаем временный коллайдер для позиции курсора
                    from baselogic.colliders import Collider
                    cursor_collider = Collider(pos, Vector2(1, 1))
                    in_bounds = check_collision_force(obj.collider, cursor_collider)
                else:
                    in_bounds = obj.in_bound(pos)
                    
                if in_bounds:
                    ui_element = obj.ui_element
                    if ui_element is not None and hasattr(ui_element, 'on_click') and callable(ui_element.on_click):
                        if ui_element.on_click(pos):
                            return True
        
        # Если ничего не найдено через сцену, используем стандартный метод
        return super().on_click(pos)
    
    def update(self, mouse_pos: Vector2):
        """
        Обновляет состояние всех кнопок и анимаций.
        
        Args:
            mouse_pos (Vector2): Текущая позиция мыши.
        """
        # Обновляем стандартные элементы UI через GameObjectList для оптимизации
        # Сначала обновляем объекты через сцену, чтобы использовать
        # оптимизированный доступ и сортировку
        for idx in self.scene.uiobjects.z_index_sorted:
            # Используем правильный доступ через список объектов
            obj = self.scene.uiobjects.objects[idx]
            if obj.is_active and hasattr(obj, 'ui_element'):
                ui_element = obj.ui_element
                if ui_element is not None and hasattr(ui_element, 'update') and callable(ui_element.update):
                    ui_element.update(mouse_pos)
        
        # Для совместимости также обновляем элементы из списка
        for element in self.elements:
            if hasattr(element, 'update'):
                element.update(mouse_pos)
        
        # Обновляем анимацию заголовка
        self._update_title_animation()
        
        # Обновляем системы частиц
        delta_time = pr.get_frame_time()
        for particle_system in self.title_particle_systems:
            particle_system.update(delta_time)
        
        # Обновляем звезды
        for star in self.stars:
            star["y"] += star["speed"] * delta_time
            if star["y"] > self.screen_height:
                star["y"] = 0
                star["x"] = random.randint(0, self.screen_width)
    
    def _update_title_animation(self):
        """
        Обновляет анимацию заголовка с движущимся градиентом.
        """
        delta_time = pr.get_frame_time()
        self.title["animation_time"] += delta_time
        
        title_length = len(self.title["text"])
        animation_speed = 0.3  # Скорость движения градиента
        color_width = 2.5      # Ширина градиентного перехода (в буквах)
        
        # Применяем движущийся градиент к буквам
        for i in range(title_length):
            # Слегка покачиваем буквы для оживления
            sine_time = self.title["animation_time"] * 2.0 + i * 0.2
            self.title["letter_offsets"][i] = math.sin(sine_time) * 2.0
            
            # Создаем движущийся градиент с плавным переходом цветов
            # Положение градиента зависит от времени
            gradient_pos = (self.title["animation_time"] * animation_speed) % (title_length + color_width * 2) - color_width
            
            # Расстояние от буквы до центра градиентного перехода
            dist_from_center = abs(i - gradient_pos)
            
            # Определяем интенсивность эффекта градиента (0-1)
            gradient_intensity = max(0, 1.0 - dist_from_center / color_width)
            
            # Создаем красивый синий спектр для градиента
            if gradient_intensity > 0:
                # Более яркие цвета в центре градиента
                r = 100 + int(155 * gradient_intensity)  # от 100 до 255
                g = 150 + int(105 * gradient_intensity)  # от 150 до 255
                b = 255  # Всегда максимально синий
            else:
                # Базовый цвет букв вне градиента (мягкий белый)
                r, g, b = 220, 220, 255
            
            # Добавляем пульсирующий эффект общей яркости
            pulse = 0.1 * math.sin(self.title["animation_time"] * 1.5)
            brightness = 1.0 + pulse
            
            # Ограничиваем значения RGB диапазоном 0-255
            r = min(255, max(0, int(r * brightness)))
            g = min(255, max(0, int(g * brightness)))
            b = min(255, max(0, int(b * brightness)))
            
            # Сохраняем итоговый цвет для буквы
            self.title["letter_colors"][i] = (r, g, b, 255)
    
    def _hsv_to_rgb(self, h, s, v):
        """
        Конвертирует HSV в RGB.
        
        Args:
            h (float): Оттенок (0-1).
            s (float): Насыщенность (0-1).
            v (float): Яркость (0-1).
            
        Returns:
            tuple: (r, g, b) значения от 0 до 1.
        """
        if s == 0.0:
            return v, v, v
            
        i = int(h * 6)
        f = (h * 6) - i
        p = v * (1 - s)
        q = v * (1 - s * f)
        t = v * (1 - s * (1 - f))
        
        i %= 6
        
        if i == 0:
            return v, t, p
        elif i == 1:
            return q, v, p
        elif i == 2:
            return p, v, t
        elif i == 3:
            return p, q, v
        elif i == 4:
            return t, p, v
        else:
            return v, p, q
    
    def draw(self, *args, **kwargs):
        """
        Отрисовывает главное меню с анимациями.
        
        Args:
            *args: Переменные аргументы.
            **kwargs: Именованные аргументы.
        """
        # Рисуем черный фон
        pr.clear_background(pr.BLACK)
        
        # Рисуем "звезды" на фоне
        for star in self.stars:
            brightness = int(255 * star["brightness"])
            pr.draw_circle(
                int(star["x"]), 
                int(star["y"]), 
                star["size"], 
                pr.Color(brightness, brightness, brightness, brightness)
            )
        
        # Рисуем системы частиц за заголовком
        for particle_system in self.title_particle_systems:
            particle_system.draw()
        
        # Рисуем заголовок с анимацией
        title_text = self.title["text"]
        title_x = self.title["x"]
        title_y = self.title["y"]
        title_font_size = self.title["font_size"]
        
        # Рисуем каждую букву отдельно для анимации
        x_pos = title_x
        for i, char in enumerate(title_text):
            offset_y = self.title["letter_offsets"][i]
            char_width = pr.measure_text(char, title_font_size)
            
            # Сначала рисуем контур буквы (черный)
            outline_thickness = 2
            outline_color = (0, 0, 0, 255)
            
            # Рисуем контур, смещая букву в 8 направлениях
            for dx in [-outline_thickness, 0, outline_thickness]:
                for dy in [-outline_thickness, 0, outline_thickness]:
                    if dx != 0 or dy != 0:  # Пропускаем центральную позицию
                        pr.draw_text(
                            char, 
                            int(x_pos + dx), 
                            int(title_y + offset_y + dy), 
                            title_font_size, 
                            pr.Color(*outline_color)
                        )
            
            # Затем рисуем основную букву
            pr.draw_text(
                char, 
                int(x_pos), 
                int(title_y + offset_y), 
                title_font_size, 
                pr.Color(*self.title["letter_colors"][i])
            )
            
            x_pos += char_width
        
        # Сначала рисуем все элементы UI через обычный способ
        # Это обеспечивает обратную совместимость
        super().draw(*args, **kwargs)
        
        # При необходимости можно также отрисовать содержимое сцены
        # Это может быть полезно для отладки
        # self.scene.draw()
