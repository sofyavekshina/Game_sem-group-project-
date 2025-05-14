import pyray as pr
from ui.abstract_ui import UIContainer
from ui.buttons import Button
from ui.particle_system import ParticleSystem, get_time_based_palette, blend_color, hsv_to_rgb
from baselogic.math import Vector2
from baselogic.scene import Scene, GameObjectList
import sys
import math
import random
import time
from datetime import datetime

class MainMenu(UIContainer):
    """
    Главное меню игры Star MSHP с анимированным заголовком и частицами.
    Поддерживает визуальные эффекты в зависимости от времени суток.
    """
    
    # Список цитат в стиле Minecraft
    SPLASH_QUOTES = [
        "Космос зовёт!",
        "Звёздный путь!",
        "Варп-двигатель активирован!",
        "Бесконечность...",
        "Всё относительно!",
        "Пятая скорость!",
        "Навстречу звёздам!",
        "В далёкой галактике...",
        "Чёрная дыра!",
        "Интерстеллар!",
        "Зови меня капитан!",
        "Луна близко!",
        "Марсиане существуют!",
        "Гравитация? Ха!",
        "Световая скорость!",
        "Чёрные дыры!",
        "Квантовый скачок!",
        "Космический мусор!",
        "Туманность Андромеды!",
        "Летим домой!",
        "Земля в иллюминаторе!",
        "Плюс космический!",
        "Нет гравитации!",
        "Неизведанное манит!",
        "Алмазная звезда!",
        "И целой вселенной мало!",
        "Звёздный десант!",
        "Очень далеко!",
        "Экзопланеты зовут!",
        "Спутники запущены!"
    ]
    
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
        # Теперь цвета для заголовка определяются временем суток
        title_base_color = self._get_title_base_color()
        self.title = {
            "text": title_text,
            "x": title_x,
            "y": title_y,
            "font_size": title_font_size,
            "color": title_base_color,
            "animation_time": 0,  # время для анимации
            "letter_offsets": [0] * len(title_text),  # смещения для каждой буквы
            "letter_colors": [title_base_color] * len(title_text),  # цвета для каждой буквы
            "base_color": title_base_color,  # сохраняем базовый цвет
            "last_update": time.time()  # для обновления цветов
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
            
        # Случайная цитата в стиле Minecraft
        splash_quote = random.choice(self.SPLASH_QUOTES)
        splash_font_size = 18
        splash_width = pr.measure_text(splash_quote, splash_font_size)
        
        # Цвет цитаты подбираем в зависимости от времени суток, но яркий
        current_hour = datetime.now().hour
        if 5 <= current_hour < 12:  # Утро
            splash_color = (255, 165, 20, 255)  # Яркий оранжевый
        elif 12 <= current_hour < 18:  # День
            splash_color = (0, 200, 255, 255)  # Яркий голубой
        elif 18 <= current_hour < 22:  # Вечер
            splash_color = (255, 60, 60, 255)  # Яркий красный
        else:  # Ночь
            splash_color = (160, 70, 255, 255)  # Яркий фиолетовый
        
        # Позиционируем цитату чётко относительно заголовка
        # Располагаем её правее и выше для лучшей видимости
        splash_x = title_x + title_width * 0.7  # Правее от центра заголовка
        splash_y = title_y - title_font_size * 0.4  # Заметно выше заголовка
        
        # Настройки цитаты с улучшенной плавностью
        self.splash = {
            "text": splash_quote,
            "x": splash_x,
            "y": splash_y,
            "font_size": splash_font_size,
            "color": splash_color,
            "base_color": splash_color,  # Для пульсации
            "rotation": -25,  # Наклон влево в градусах
            "animation_time": random.uniform(0, math.pi * 2),  # Случайное начало анимации
            "pulse_speed": 0.8,  # Значительно замедлена для более плавного и изящного эффекта
            "scale": 1.0  # Базовый масштаб
        }
        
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
        Упрощенная и более надежная реализация.
        
        Args:
            pos (Vector2): Позиция клика.
            
        Returns:
            bool: True если клик был обработан, False в противном случае.
        """
        try:
            # Извлекаем координаты точки клика
            mouse_x, mouse_y = 0, 0
            if hasattr(pos, 'x') and hasattr(pos, 'y'):
                mouse_x, mouse_y = pos.x, pos.y
            elif isinstance(pos, (tuple, list)) and len(pos) >= 2:
                mouse_x, mouse_y = pos[0], pos[1]
            
            # ПРОСТОЙ ПРЯМОЙ ПОДХОД: проверяем каждую кнопку по отдельности
            processed = False
            
            # Проходим по всем кнопкам напрямую
            if hasattr(self, 'start_button') and self.start_button:
                if self.start_button.on_click(pos):
                    return True
                    
            if hasattr(self, 'continue_button') and self.continue_button:
                if self.continue_button.on_click(pos):
                    return True
                    
            if hasattr(self, 'settings_button') and self.settings_button:
                if self.settings_button.on_click(pos):
                    return True
                    
            if hasattr(self, 'exit_button') and self.exit_button:
                if self.exit_button.on_click(pos):
                    return True
                    
            # Пробуем напрямую обработать клик через список UI-элементов
            # Проходим все элементы в порядке добавления (сверху вниз)
            if hasattr(self, 'elements'):
                for element in reversed(self.elements):
                    try:
                        # Проверяем наличие метода on_click
                        if hasattr(element, 'on_click'):
                            # Вызываем метод on_click у UI-элемента
                            result = element.on_click(pos)
                            # Если метод вернул True, значит клик был обработан
                            if result:
                                return True
                    except Exception as e:
                        print(f"Ошибка при вызове on_click: {e}")
            
            # Клик не был обработан ни одним элементом
            return False
            
        except Exception as e:
            print(f"Критическая ошибка при обработке клика в MainMenu: {e}")
            return False
    
    def update(self, mouse_pos: Vector2):
        """
        Обновляет состояние всех кнопок и анимаций с улучшенной обработкой ошибок.
        
        Args:
            mouse_pos (Vector2): Текущая позиция мыши.
        """
        try:
            # Обновляем стандартные элементы UI через GameObjectList для оптимизации
            # Добавляем проверку наличия атрибута z_index_sorted в uiobjects
            if hasattr(self.scene, 'uiobjects') and hasattr(self.scene.uiobjects, 'z_index_sorted'):
                try:
                    sorted_indices = self.scene.uiobjects.z_index_sorted
                    for idx in sorted_indices:
                        try:
                            # Проверяем наличие индекса в словаре объектов
                            if idx not in self.scene.uiobjects.objects:
                                continue
                                
                            # Используем правильный доступ через список объектов
                            obj = self.scene.uiobjects.objects[idx]
                            if obj is None:
                                continue
                                
                            if obj.is_active and hasattr(obj, 'ui_element'):
                                ui_element = obj.ui_element
                                if ui_element is not None and hasattr(ui_element, 'update') and callable(ui_element.update):
                                    try:
                                        ui_element.update(mouse_pos)
                                    except Exception as e:
                                        print(f"Ошибка при обновлении UI элемента {obj.name}: {e}")
                        except Exception as e:
                            print(f"Ошибка при обработке объекта с индексом {idx}: {e}")
                            continue
                except Exception as e:
                    print(f"Ошибка при доступе к отсортированным объектам: {e}")
            
            # Для совместимости также обновляем элементы из списка
            if hasattr(self, 'elements'):
                for element in self.elements:
                    if hasattr(element, 'update'):
                        try:
                            element.update(mouse_pos)
                        except Exception as e:
                            print(f"Ошибка при обновлении элемента из списка: {e}")
            
            try:
                # Обновляем анимацию заголовка
                self._update_title_animation()
            except Exception as e:
                print(f"Ошибка при обновлении анимации заголовка: {e}")
            
            try:
                # Обновляем анимацию цитаты
                self._update_splash_animation()
            except Exception as e:
                print(f"Ошибка при обновлении анимации цитаты: {e}")
                
        except Exception as e:
            # Глобальный обработчик ошибок
            print(f"Критическая ошибка при обновлении главного меню: {e}")
        
        # Обновляем системы частиц с защитой от ошибок
        try:
            delta_time = pr.get_frame_time()
        except Exception as e:
            print(f"Ошибка при получении delta_time: {e}")
            delta_time = 0.016  # По умолчанию ~60 FPS
            
        try:
            # Обновляем каждую систему частиц с защитой
            if hasattr(self, 'title_particle_systems'):
                for i, particle_system in enumerate(self.title_particle_systems):
                    try:
                        if particle_system is not None and hasattr(particle_system, 'update'):
                            particle_system.update(delta_time)
                    except Exception as e:
                        print(f"Ошибка при обновлении системы частиц #{i}: {e}")
        except Exception as e:
            print(f"Общая ошибка при обновлении систем частиц: {e}")
        
        # Обновляем звезды с защитой от ошибок
        try:
            if hasattr(self, 'stars') and hasattr(self, 'screen_height') and hasattr(self, 'screen_width'):
                import random
                for i, star in enumerate(self.stars):
                    try:
                        star["y"] += star["speed"] * delta_time
                        if star["y"] > self.screen_height:
                            star["y"] = 0
                            star["x"] = random.randint(0, self.screen_width)
                    except Exception as e:
                        print(f"Ошибка при обновлении звезды #{i}: {e}")
        except Exception as e:
            print(f"Общая ошибка при обновлении звезд: {e}")
    
    def _update_title_animation(self):
        """
        Обновляет анимацию заголовка с движущимся градиентом.
        Добавлена улучшенная обработка ошибок.
        """
        try:
            try:
                delta_time = pr.get_frame_time()
            except Exception as e:
                print(f"Ошибка при получении delta_time для анимации заголовка: {e}")
                delta_time = 0.016  # По умолчанию ~60 FPS
                
            # Проверяем наличие необходимых свойств
            if not hasattr(self, 'title') or not isinstance(self.title, dict):
                print("Отсутствует словарь title для анимации заголовка")
                return
                
            if "animation_time" not in self.title:
                self.title["animation_time"] = 0.0
                
            self.title["animation_time"] += delta_time
            
            # Проверяем наличие текста и необходимых массивов
            if "text" not in self.title or not self.title["text"]:
                print("Отсутствует текст в title для анимации")
                return
                
            title_length = len(self.title["text"])
            
            # Инициализируем массивы при необходимости
            if "letter_offsets" not in self.title or len(self.title["letter_offsets"]) != title_length:
                self.title["letter_offsets"] = [0.0] * title_length
                
            if "letter_colors" not in self.title or len(self.title["letter_colors"]) != title_length:
                base_color = (220, 220, 255, 255)
                self.title["letter_colors"] = [base_color] * title_length
                
            animation_speed = 0.3  # Скорость движения градиента
            color_width = 2.5      # Ширина градиентного перехода (в буквах)
            
            # Применяем движущийся градиент к буквам
            for i in range(title_length):
                try:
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
                        
                    # Сохраняем цвет с альфа-каналом
                    self.title["letter_colors"][i] = (r, g, b, 255)
                    
                except Exception as e:
                    print(f"Ошибка при обновлении буквы {i} в анимации заголовка: {e}")
                    # В случае ошибки используем базовый цвет
                    self.title["letter_colors"][i] = (220, 220, 255, 255)
                    self.title["letter_offsets"][i] = 0.0
                    
        except Exception as e:
            print(f"Критическая ошибка в _update_title_animation: {e}")
            
            # Добавляем пульсирующий эффект общей яркости
            pulse = 0.1 * math.sin(self.title["animation_time"] * 1.5)
            brightness = 1.0 + pulse
            
            # Ограничиваем значения RGB диапазоном 0-255
            r = min(255, max(0, int(r * brightness)))
            g = min(255, max(0, int(g * brightness)))
            b = min(255, max(0, int(b * brightness)))
            
            # Сохраняем итоговый цвет для буквы
            self.title["letter_colors"][i] = (r, g, b, 255)
    
    def _get_title_base_color(self):
        """
        Возвращает базовый цвет заголовка в зависимости от времени суток.
        
        Returns:
            tuple: (r, g, b, a) - RGBA цвет для заголовка.
        """
        # Определяем текущий час
        current_hour = datetime.now().hour
        
        # Используем разные цвета для разного времени суток
        if 5 <= current_hour < 10:  # Раннее утро
            return (230, 180, 80, 255)  # Золотистый восход
        elif 10 <= current_hour < 16:  # День
            return (100, 160, 255, 255)  # Яркий голубой
        elif 16 <= current_hour < 20:  # Вечер
            return (220, 120, 70, 255)  # Оранжево-закатный
        else:  # Ночь
            return (70, 90, 190, 255)  # Темно-синий
    
    def _update_splash_animation(self):
        """
        Обновляет анимацию цитаты Minecraft с плавной пульсацией из центра.
        Добавлена улучшенная обработка ошибок.
        """
        try:
            # Проверяем наличие необходимых свойств и правильность типов
            if not hasattr(self, 'splash') or not isinstance(self.splash, dict):
                print("Отсутствует словарь splash для анимации цитаты")
                return
                
            try:
                delta_time = pr.get_frame_time()
            except Exception as e:
                print(f"Ошибка при получении delta_time для анимации цитаты: {e}")
                delta_time = 0.016  # По умолчанию ~60 FPS
                
            # Инициализируем значения при необходимости
            if "animation_time" not in self.splash:
                self.splash["animation_time"] = 0.0
                
            if "pulse_speed" not in self.splash:
                self.splash["pulse_speed"] = 0.8  # Скорость пульсации
                
            # Обновляем время анимации
            self.splash["animation_time"] += delta_time * self.splash["pulse_speed"]
            
            # Используем квадрат синуса для более плавной пульсации
            # sin^2 создаёт более плавное ускорение и замедление при пиках
            sin_value = math.sin(self.splash["animation_time"])
            pulse_factor = sin_value * sin_value * 0.5 + 0.5  # Более плавная функция от 0 до 1
            
            # Настраиваем амплитуду пульсации более точно
            min_scale = 0.92  # Минимальный масштаб (92% от оригинала)
            max_scale = 1.18  # Максимальный масштаб (118% от оригинала)
            scale_range = max_scale - min_scale
            
            # Применяем улучшенную функцию пульсации для более плавного результата
            self.splash["scale"] = min_scale + pulse_factor * scale_range
            
            # Проверяем наличие базового цвета
            if "base_color" not in self.splash:
                self.splash["base_color"] = (255, 255, 0, 255)  # Желтый цвет по умолчанию
                
            # Изменяем яркость цвета, синхронизируя с изменением размера
            base_color = self.splash["base_color"]
            
            # Проверяем формат цвета
            if not isinstance(base_color, (list, tuple)) or len(base_color) < 3:
                base_color = (255, 255, 0, 255)  # Запасной вариант
                
            # Распаковываем значения цвета с защитой от ошибок
            if len(base_color) >= 4:
                r, g, b, a = base_color
            elif len(base_color) == 3:
                r, g, b = base_color
                a = 255
            else:
                r, g, b, a = 255, 255, 0, 255  # Запасной вариант
                
            # Делаем цвет более ярким во время пульсации
            min_brightness = 0.85  # Минимальная яркость (85% от оригинала)
            max_brightness = 1.15  # Максимальная яркость (115% от оригинала)
            brightness_range = max_brightness - min_brightness
            bright_factor = min_brightness + pulse_factor * brightness_range
            
            # Применяем яркость с проверкой диапазона
            r = min(255, max(0, int(r * bright_factor)))
            g = min(255, max(0, int(g * bright_factor)))
            b = min(255, max(0, int(b * bright_factor)))
            
            # Обновляем текущий цвет
            self.splash["color"] = (r, g, b, a)
            
        except Exception as e:
            print(f"Критическая ошибка в _update_splash_animation: {e}")
            # Устанавливаем безопасные значения по умолчанию
            if hasattr(self, 'splash'):
                self.splash["scale"] = 1.0
                self.splash["color"] = (255, 255, 0, 255)
    

    
    def draw(self, *args, **kwargs):
        """
        Отрисовывает главное меню с анимациями.
        Добавлена улучшенная обработка ошибок.
        
        Args:
            *args: Переменные аргументы.
            **kwargs: Именованные аргументы.
        """
        try:
            # Рисуем черный фон
            try:
                pr.clear_background(pr.BLACK)
            except Exception as e:
                print(f"Ошибка при очистке фона: {e}")
            
            # Рисуем "звезды" на фоне с защитой от ошибок
            try:
                if hasattr(self, 'stars'):
                    for i, star in enumerate(self.stars):
                        try:
                            if not isinstance(star, dict):
                                continue
                                
                            # Проверяем наличие необходимых ключей
                            required_keys = ["x", "y", "size", "brightness"]
                            if not all(key in star for key in required_keys):
                                # Если не хватает ключей, пропускаем эту звезду
                                continue
                                
                            # Безопасное получение значений
                            brightness = min(255, max(0, int(255 * star["brightness"])))
                            x = int(star["x"])
                            y = int(star["y"])
                            size = float(star["size"])
                            
                            pr.draw_circle(
                                x, y, size, 
                                pr.Color(brightness, brightness, brightness, brightness)
                            )
                        except Exception as e:
                            print(f"Ошибка при отрисовке звезды #{i}: {e}")
            except Exception as e:
                print(f"Общая ошибка при отрисовке звезд: {e}")
            
            # Рисуем системы частиц с защитой от ошибок
            try:
                if hasattr(self, 'title_particle_systems'):
                    for i, particle_system in enumerate(self.title_particle_systems):
                        try:
                            if particle_system is not None and hasattr(particle_system, 'draw'):
                                particle_system.draw()
                        except Exception as e:
                            print(f"Ошибка при отрисовке системы частиц #{i}: {e}")
            except Exception as e:
                print(f"Общая ошибка при отрисовке систем частиц: {e}")
            
            # Рисуем заголовок с анимацией и защитой от ошибок
            try:
                if hasattr(self, 'title') and isinstance(self.title, dict):
                    if "text" not in self.title or "x" not in self.title or "y" not in self.title or "font_size" not in self.title:
                        print("Отсутствуют необходимые ключи в title")
                        return
                        
                    title_text = self.title["text"]
                    title_x = self.title["x"]
                    title_y = self.title["y"]
                    title_font_size = self.title["font_size"]
        
                    # Проверяем наличие массивов для анимации букв
                    if "letter_offsets" not in self.title or "letter_colors" not in self.title:
                        print("Отсутствуют массивы для анимации букв")
                        self._update_title_animation()  # Попытка инициализировать
                        
                    # Если все ок, рисуем каждую букву отдельно для анимации
                    x_pos = title_x
                    for i, char in enumerate(title_text):
                        try:
                            # Безопасное получение смещения
                            offset_y = 0
                            if "letter_offsets" in self.title and i < len(self.title["letter_offsets"]):
                                offset_y = self.title["letter_offsets"][i]
                                
                            # Безопасное измерение ширины символа
                            try:
                                char_width = pr.measure_text(char, title_font_size)
                            except Exception as e:
                                print(f"Ошибка при измерении символа '{char}': {e}")
                                char_width = title_font_size // 2  # Запасное значение
                            
                            # Сначала рисуем контур буквы (черный)
                            outline_thickness = 2
                            outline_color = (0, 0, 0, 255)
                            
                            # Рисуем контур, смещая букву в 8 направлениях
                            for dx in [-outline_thickness, 0, outline_thickness]:
                                for dy in [-outline_thickness, 0, outline_thickness]:
                                    if dx != 0 or dy != 0:  # Пропускаем центральную позицию
                                        try:
                                            pr.draw_text(
                                                char, 
                                                int(x_pos + dx), 
                                                int(title_y + offset_y + dy), 
                                                title_font_size, 
                                                pr.Color(*outline_color)
                                            )
                                        except Exception as e:
                                            print(f"Ошибка при отрисовке контура символа '{char}': {e}")
                            
                            # Затем рисуем основную букву
                            try:
                                # Безопасное получение цвета
                                color = (220, 220, 255, 255)  # Цвет по умолчанию
                                if "letter_colors" in self.title and i < len(self.title["letter_colors"]):
                                    color = self.title["letter_colors"][i]
                                
                                pr.draw_text(
                                    char, 
                                    int(x_pos), 
                                    int(title_y + offset_y), 
                                    title_font_size, 
                                    pr.Color(*color)
                                )
                            except Exception as e:
                                print(f"Ошибка при отрисовке символа '{char}': {e}")
                            
                            x_pos += char_width
                        except Exception as e:
                            print(f"Общая ошибка при обработке символа #{i}: {e}")
                            x_pos += title_font_size // 2  # Перемещаем позицию в случае ошибки
            except Exception as e:
                print(f"Общая ошибка при отрисовке заголовка: {e}")
            
            # Отрисовка цитаты удалена по запросу пользователя
            
            # Сначала рисуем все элементы UI через обычный способ
            # Это обеспечивает обратную совместимость
            try:
                super().draw(*args, **kwargs)
            except Exception as e:
                print(f"Ошибка при отрисовке UI через базовый класс: {e}")
                
        except Exception as e:
            print(f"Критическая ошибка в методе draw: {e}")
