"""
Модуль меню новой игры, где пользователь вводит имя для сохранения.
"""
import pyray as pr
import random
import math
import os
from datetime import datetime
from ui.abstract_ui import UIContainer
from ui.buttons import Button
from ui.text_input import TextInput
from ui.save_game_manager import SaveGameManager
from baselogic.math import Vector2
from baselogic.scene import Scene, GameObjectList

class NewGameMenu(UIContainer):
    """
    Меню создания новой игры, где пользователь вводит имя для своего сохранения.
    """
    
    def __init__(self, screen_width: int, screen_height: int, 
                 back_callback=None, start_game_callback=None):
        """
        Инициализирует меню новой игры.
        
        Args:
            screen_width (int): Ширина экрана.
            screen_height (int): Высота экрана.
            back_callback (callable): Функция для возврата в предыдущее меню.
            start_game_callback (callable): Функция для запуска новой игры.
        """
        super().__init__()
        
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.back_callback = back_callback
        self.start_game_callback = start_game_callback
        
        # Устанавливаем размер контейнера
        self.width = screen_width
        self.height = screen_height
        self.x = 0
        self.y = 0
        
        # Инициализируем GameObjectList для сцены
        self.scene = Scene()
        self.ui_objects = GameObjectList()
        self.scene.objects = self.ui_objects
        
        # Создаем менеджер сохранений
        self.save_manager = SaveGameManager(os.path.join(os.getcwd(), "saves"))
        
        # Последнее сохранение (будет заполнено, когда пользователь введет имя)
        self.save_data = None
        
        # Настройка UI
        self._setup_ui(screen_width, screen_height)
        
        # Загружаем звездный фон (как в MainMenu)
        self.stars = []
        for _ in range(100):  # Больше звезд для красивого фона
            self.stars.append({
                "x": random.randint(0, screen_width),
                "y": random.randint(0, screen_height),
                "size": random.uniform(1, 3),
                "speed": random.uniform(5, 20),
                "brightness": random.uniform(0.3, 1.0)
            })
            
        # Начальное время для анимации
        self.animation_time = 0
        
        # Добавляем эффект свечения для заголовка
        self.title_glow = 0
        self.title_pulse_speed = 1.2
        
        # Для частиц
        self.particles = []
    
    def _setup_ui(self, screen_width: int, screen_height: int):
        """
        Настраивает элементы пользовательского интерфейса.
        
        Args:
            screen_width (int): Ширина экрана.
            screen_height (int): Высота экрана.
        """
        # Масштабирование и отступы
        title_font_size = 40
        button_font_size = 24
        input_font_size = 28
        
        # Заголовок
        title_x = screen_width // 2 - 200
        title_y = 100
        
        # Поле ввода
        input_width = 500
        input_height = 60
        input_x = screen_width // 2 - input_width // 2
        input_y = screen_height // 2 - 30
        
        # Кнопки
        button_width = 250
        button_height = 60
        button_padding = 20
        
        start_button_x = screen_width // 2 - button_width - button_padding
        back_button_x = screen_width // 2 + button_padding
        buttons_y = screen_height - 150
        
        # Текстовое поле ввода
        self.name_input = TextInput(
            input_x, input_y,
            input_width, input_height,
            placeholder="Введите имя сохранения...",
            font_size=input_font_size,
            text_color=(220, 220, 255, 255),
            border_color=(100, 140, 255, 255),
            background_color=(5, 10, 40, 200),
            max_length=30,
            on_enter_callback=self.on_create_save
        )
        
        # Кнопка "Создать" (изменим цвет на более значимый, так как это основное действие)
        start_button = Button(
            start_button_x,
            buttons_y,
            button_width, button_height,
            "Создать", button_font_size,
            self.on_create_save,
            background_color=(40, 100, 80, 220),  # Зеленоватый оттенок
            hover_color=(60, 160, 120, 240),  # Уменьшили альфа-канал до безопасного значения
            text_color=(220, 220, 220, 255)  # Светлый текст
        )
        
        # Кнопка "Назад"
        back_button = Button(
            back_button_x,
            buttons_y,
            button_width, button_height,
            "Назад", button_font_size,
            self.back_callback,
            background_color=(80, 40, 40, 220),  # Красноватый оттенок
            hover_color=(160, 60, 60, 240),  # Уменьшили альфа-канал до безопасного значения
            text_color=(220, 220, 220, 255)  # Светлый текст
        )
        
        # Добавляем кнопки как в контейнер UI, так и в сцену
        self._add_button_with_gameobject(start_button, "start_button", 10)
        self._add_button_with_gameobject(back_button, "back_button", 10)
    
    def _add_button_with_gameobject(self, button, name, z_index):
        """
        Добавляет кнопку как в контейнер UI, так и в сцену.
        
        Args:
            button (Button): Кнопка для добавления.
            name (str): Имя объекта.
            z_index (int): Z-индекс объекта.
        """
        # Добавляем в контейнер (только для UI логики, без GameObjectList)
        self.elements.append(button)
        
        # Создаем простой GameObject без сложных глубоких копий
        from baselogic.objects import GameObject
        from baselogic.colliders import Collider
        from baselogic.math import Vector2
        
        position = Vector2(button.x, button.y)
        size = Vector2(button.width, button.height)
        
        # Создаем GameObject напрямую
        gameobject = GameObject(
            name=name,
            position=position,
            size=size,
            z_index=z_index,
            is_active=True
        )
        
        # Добавляем простой коллайдер
        gameobject.collider = Collider(
            position=Vector2(0, 0),  # Относительные координаты
            size=Vector2(1, 1),      # Относительный размер (1x1 = 100% объекта)
            z_index=z_index,
            gameobject=gameobject
        )
        
        # Обновляем абсолютные координаты коллайдера
        gameobject.collider.update_absolute_position()
        gameobject.collider.update_absolute_size()
        
        # Сохраняем ссылку на UI элемент напрямую (без deepcopy)
        gameobject.__dict__['ui_element'] = button
        
        # Добавляем тег для идентификации
        gameobject.add_tag("ui_element")
        
        # Переопределяем обработку колизий для клика
        original_on_collision_enter = gameobject.on_collision_enter
        
        def new_on_collision_enter(obj, gameobject):
            # Вызываем оригинальный метод, если есть
            original_on_collision_enter(gameobject)
            
            # Если это событие от мыши (должен быть специальный тег)
            if gameobject.check_tag("mouse"):
                # Вызываем метод on_click UI элемента
                if hasattr(obj.ui_element, 'on_click'):
                    obj.ui_element.on_click(gameobject.position)
        
        # Заменяем метод обработки коллизий
        gameobject.on_collision_enter = lambda gameobject: new_on_collision_enter(gameobject, gameobject)
        
        # Добавляем в GameObjectList с флагом do_copy=False
        self.ui_objects.add(gameobject, do_copy=False)
    
    def on_create_save(self, save_name=None):
        """
        Обрабатывает создание нового сохранения и запуск игры.
        
        Args:
            save_name (str, optional): Имя сохранения. Если не указано, берется из поля ввода.
        """
        # Проверяем, есть ли имя сохранения
        save_name = save_name or self.name_input.get_text()
        
        if not save_name:
            return  # Пустое имя, не создаем сохранение
        
        # Создаем новое сохранение
        save_id = datetime.now().strftime("%Y%m%d%H%M%S")
        
        # Подготавливаем базовые данные сохранения
        self.save_data = {
            "id": save_id,
            "player_name": save_name,
            "created_at": datetime.now().isoformat(),
            "game_progress": 0,
            "game_state": "initial",
            "level": 1,
            "stats": {
                "health": 100,
                "energy": 100,
                "score": 0
            }
        }
        
        # Сохраняем данные
        if self.save_manager.save_game(save_id, self.save_data, name=save_name):
            print(f"Сохранение создано: {save_name}")
            
            # Запускаем новую игру с этим сохранением
            if self.start_game_callback:
                self.start_game_callback(self.save_data)
    
    def on_click(self, pos: Vector2) -> bool:
        """
        Обрабатывает клик для всех UI элементов в меню.
        
        Args:
            pos (Vector2): Позиция клика.
            
        Returns:
            bool: True если клик был обработан, False в противном случае.
        """
        # Сначала проверяем поле ввода
        if self.name_input.on_click(pos):
            return True
        
        # Затем обрабатываем клики кнопок
        for element in self.elements:
            if hasattr(element, 'on_click') and element.on_click(pos):
                return True
        
        return False
    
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
        
        # Обновляем поле ввода
        self.name_input.update()
        
        # Обновляем звезды на фоне
        for star in self.stars:
            star["y"] += star["speed"] * delta_time
            if star["y"] > self.screen_height:
                star["y"] = 0
                star["x"] = random.randint(0, self.screen_width)
                star["speed"] = random.uniform(5, 20)
                star["size"] = random.uniform(1, 3)
                star["brightness"] = random.uniform(0.3, 1.0)
        
        # Обновляем частицы
        for i in range(len(self.particles) - 1, -1, -1):
            particle = self.particles[i]
            particle["life"] -= delta_time
            if particle["life"] <= 0:
                self.particles.pop(i)
                continue
                
            particle["x"] += particle["vx"] * delta_time
            particle["y"] += particle["vy"] * delta_time
            particle["size"] -= delta_time * particle["decay_rate"]
    
    def draw(self, *args, **kwargs):
        """
        Отрисовывает меню создания новой игры.
        
        Args:
            *args: Переменные аргументы.
            **kwargs: Именованные аргументы.
        """
        # Рисуем фон (космос со звездами)
        pr.draw_rectangle(0, 0, self.screen_width, self.screen_height, pr.BLACK)
        
        # Рисуем звезды
        for star in self.stars:
            brightness = min(255, int(255 * star["brightness"]))
            pr.draw_circle(
                int(star["x"]), 
                int(star["y"]), 
                star["size"], 
                pr.Color(brightness, brightness, brightness, brightness)
            )
        
        # Рисуем заголовок с эффектом свечения
        title_text = "Новая игра"
        title_font_size = 40
        title_width = pr.measure_text(title_text, title_font_size)
        title_x = self.screen_width // 2 - title_width // 2
        title_y = 100
        
        # Эффект свечения для текста с ограничением значений до 255
        glow_intensity = int(200 * self.title_glow)
        r = min(255, 150 + glow_intensity // 3)
        g = min(255, 150 + glow_intensity // 3)
        b = min(255, 200 + glow_intensity // 2)
        glow_color = (r, g, b, 255)
        
        # Рисуем текст заголовка
        pr.draw_text(
            title_text,
            title_x, title_y,
            title_font_size,
            pr.Color(*glow_color)
        )
        
        # Рисуем подсказку над полем ввода
        hint_text = "Введите имя для вашего сохранения:"
        hint_font_size = 24
        hint_width = pr.measure_text(hint_text, hint_font_size)
        hint_x = self.screen_width // 2 - hint_width // 2
        hint_y = self.screen_height // 2 - 80
        
        pr.draw_text(
            hint_text,
            hint_x, hint_y,
            hint_font_size,
            pr.WHITE
        )
        
        # Рисуем поле ввода
        self.name_input.draw()
        
        # Рисуем частицы
        for particle in self.particles:
            alpha = min(255, int(255 * (particle["life"] / particle["max_life"])))
            color = pr.Color(
                min(255, particle["color"][0]),
                min(255, particle["color"][1]),
                min(255, particle["color"][2]),
                alpha
            )
            pr.draw_circle(
                int(particle["x"]),
                int(particle["y"]),
                particle["size"],
                color
            )
        
        # Рисуем все элементы UI
        for element in self.elements:
            if hasattr(element, 'draw'):
                element.draw()
    
    def add_particle_effect(self, x, y, color=(255, 255, 255), count=10):
        """
        Добавляет эффект частиц в указанной позиции.
        
        Args:
            x (int): X-координата эффекта.
            y (int): Y-координата эффекта.
            color (tuple): Базовый цвет частиц (r,g,b).
            count (int): Количество частиц.
        """
        for _ in range(count):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(50, 150)
            self.particles.append({
                "x": x,
                "y": y,
                "vx": math.cos(angle) * speed,
                "vy": math.sin(angle) * speed,
                "size": random.uniform(1, 3),
                "color": color,
                "life": random.uniform(0.3, 1.0),
                "max_life": 1.0,
                "decay_rate": random.uniform(0.5, 2.0)
            })