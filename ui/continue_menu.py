import pyray as pr
import os
import random
import math
from datetime import datetime
from ui.abstract_ui import UIContainer
from ui.buttons import Button
from ui.save_game_item import SaveGameItem
from ui.save_game_manager import SaveGameManager
from ui.transitions import FadeTransition
from baselogic.math import Vector2
from baselogic.scene import Scene, GameObjectList

class ContinueMenu(UIContainer):
    """
    Меню продолжения игры со списком сохранений.
    """
    
    def __init__(self, screen_width: int, screen_height: int, on_back=None, on_load_game=None):
        """
        Инициализирует меню продолжения игры.
        
        Args:
            screen_width (int): Ширина экрана.
            screen_height (int): Высота экрана.
            on_back (callable, optional): Функция для возврата в главное меню. По умолчанию None.
            on_load_game (callable, optional): Функция для загрузки игры. По умолчанию None.
        """
        super().__init__()
        
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.on_back = on_back
        self.on_load_game = on_load_game
        
        # Создаем сцену для хранения UI объектов
        self.scene = Scene(name="continue_menu_scene")
        
        # Устанавливаем размер контейнера
        self.width = screen_width
        self.height = screen_height
        self.x = 0
        self.y = 0
        
        # Создаем менеджер сохранений
        self.save_manager = SaveGameManager("saves")
        
        # Инициализируем переменные для прокрутки
        self.scroll_offset = 0
        self.max_scroll = 0
        self.scroll_speed = 40  # Увеличенная скорость прокрутки для большего удобства
        
        # Заголовок меню с анимацией
        title_text = "Продолжить игру"
        title_font_size = 40
        title_width = pr.measure_text(title_text, title_font_size)
        title_x = (screen_width - title_width) // 2
        title_y = 30
        
        self.title = {
            "text": title_text,
            "x": title_x,
            "y": title_y,
            "font_size": title_font_size,
            "color": (255, 255, 255, 255),
            "animation_time": 0,  # время для анимации
            "glow_factor": 0      # фактор свечения
        }
        
        # Создаем кнопки с новым дизайном
        button_width = 200
        button_height = 50
        button_font_size = 24
        
        # Кнопка "Назад" - делаем более заметной
        back_button = Button(
            20, screen_height - button_height - 20,
            button_width, button_height,
            "« НАЗАД", button_font_size + 4,  # Увеличиваем размер шрифта
            on_back,
            background_color=(40, 40, 80, 180),  # Добавляем фон для лучшей видимости
            hover_color=(60, 60, 120, 200)
        )
        
        self._add_button_with_gameobject(back_button, "back_button", 1000)
        
        # Параметры уже инициализированы выше
        
        # Анимация перехода
        self.transition = FadeTransition(0.5)
        
        # Список элементов сохранений
        self.save_items = []
        
        # Загружаем список сохраненных игр
        self.saved_games = []
        self.load_saved_games()
        
        # Фон с "звездами" (аналогично главному меню, но медленнее)
        self.stars = []
        for _ in range(50):
            self.stars.append({
                "x": random.randint(0, screen_width),
                "y": random.randint(0, screen_height),
                "size": random.uniform(1, 2),
                "speed": random.uniform(5, 15),
                "brightness": random.uniform(0.3, 0.7)
            })
    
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
        except Exception as e:
            print(f"Ошибка при добавлении кнопки {name} в сцену: {e}")
            
    def load_saved_games(self):
        """
        Загружает информацию о сохраненных играх из менеджера сохранений.
        """
        self.saved_games = self.save_manager.get_all_saves()
        self.create_save_items()
    
    def create_save_items(self):
        """
        Создает элементы интерфейса для отображения сохраненных игр.
        """
        # Сначала очищаем существующие элементы сохранений
        new_elements = [element for element in self.elements if not isinstance(element, SaveGameItem)]
        self.elements = new_elements
        self.save_items = []
        
        # Создаем новые элементы
        save_item_width = 600
        save_item_height = 100
        save_item_x = (self.screen_width - save_item_width) // 2
        save_item_start_y = 120
        save_item_spacing = save_item_height + 20  # Увеличено пространство между элементами
        
        for i, save_info in enumerate(self.saved_games):
            # Форматируем время игры
            game_time_secs = save_info.get("game_time", 0)
            if isinstance(game_time_secs, str):
                game_time_str = game_time_secs  # Если это уже строка, оставляем как есть
            else:
                game_time_str = self.save_manager.format_game_time(game_time_secs)
            
            # Форматируем информацию для отображения
            display_info = {
                "id": save_info.get("id", f"save_{i}"),
                "name": save_info.get("name", "Сохранение без имени"),
                "date": save_info.get("date", "Неизвестная дата"),
                "play_time": game_time_str,
                "raw_data": save_info  # Сохраняем оригинальные данные для загрузки
            }
            
            save_item = SaveGameItem(
                save_item_x,
                save_item_start_y + i * save_item_spacing,
                save_item_width,
                save_item_height,
                display_info,
                self.select_save_game
            )
            
            # Исходная позиция Y для прокрутки уже установлена в конструкторе SaveGameItem
            
            self.save_items.append(save_item)
            
            # Добавляем элемент сохранения и как стандартный элемент, 
            # и как GameObject в сцену для оптимизации
            try:
                # Имя с номером для уникальности
                save_item_name = f"save_item_{i}"
                # Z-индекс зависит от порядка (элементы выше должны быть первыми в порядке кликов)
                save_z_index = 100 - i
                
                # Только для элементов с явными размерами и координатами
                if hasattr(save_item, 'x') and hasattr(save_item, 'y') and hasattr(save_item, 'width') and hasattr(save_item, 'height'):
                    # Создаем GameObject с коллайдером для элемента сохранения
                    save_obj = save_item.to_game_object(z_index=save_z_index, name=save_item_name, create_collider=True)
                    # Добавляем тег для поиска
                    save_obj.add_tag("save_item")
                    # Добавляем в сцену
                    self.scene.uiobjects.add(save_obj, do_copy=False)
            except Exception as e:
                print(f"Ошибка при добавлении элемента сохранения в сцену: {e}")
                
            # Добавляем в стандартный список для обратной совместимости
            self.add_element(save_item)
    

    def on_click(self, pos: Vector2) -> bool:
        """
        Обрабатывает клик мыши в меню.
        
        Args:
            pos (Vector2): Позиция клика.
            
        Returns:
            bool: True если клик был обработан, False в противном случае.
        """
        # Сначала проверяем клики стандартных элементов (обычных кнопок) через сцену
        # Проходим объекты в порядке убывания z-индекса (сверху вниз)
        for i in reversed(self.scene.uiobjects.z_index_sorted):
            obj = self.scene.uiobjects[i]
            # Проверяем только активные объекты с тегом button
            if obj.is_active and obj.check_tag("button") and hasattr(obj, 'ui_element'):
                # Проверяем, находится ли объект под курсором с учетом коллайдера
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
                    # Безопасное получение ui_element, если он существует
                    if hasattr(obj, 'ui_element'):
                        ui_element = getattr(obj, 'ui_element', None)
                        if ui_element is not None and hasattr(ui_element, 'on_click') and callable(ui_element.on_click):
                            if ui_element.on_click(pos):
                                return True
        
        # Проверяем клики на элементах сохранений с учетом прокрутки
        if self.save_items:
            # Корректируем позицию клика с учетом прокрутки для GameObjects в сцене
            scrolled_pos = Vector2(pos.x, pos.y + self.scroll_offset)
            
            # Проходим объекты в порядке убывания z-индекса (сверху вниз)
            for i in reversed(self.scene.uiobjects.z_index_sorted):
                obj = self.scene.uiobjects[i]
                # Проверяем только активные объекты с тегом save_item
                if obj.is_active and obj.check_tag("save_item") and hasattr(obj, 'ui_element'):
                    # Безопасное получение ui_element
                    ui_element = getattr(obj, 'ui_element', None)
                    if ui_element is None:
                        continue
                    
                    # Проверяем видимость элемента
                    if self._is_item_visible(ui_element) and hasattr(ui_element, 'on_click') and callable(ui_element.on_click):
                        # Проверяем, находится ли объект под курсором с учетом прокрутки
                        # Для этого временно изменяем позицию коллайдера
                        if obj.collider and hasattr(obj.collider, 'position'):
                            try:
                                # Сохраняем оригинальную позицию коллайдера для последующего восстановления
                                original_position = Vector2(obj.collider.position.x, obj.collider.position.y)
                                
                                # Временно изменяем позицию коллайдера с учетом прокрутки
                                obj.collider.position = Vector2(original_position.x, original_position.y - self.scroll_offset)
                                
                                # Используем функцию check_collision_force для безопасной проверки
                                in_bounds = False
                                # Используем функцию check_collision из модуля colliders
                                from baselogic.colliders import check_collision_force
                                # Создаем временный коллайдер для позиции курсора
                                from baselogic.colliders import Collider
                                cursor_collider = Collider(pos, Vector2(1, 1))
                                in_bounds = check_collision_force(obj.collider, cursor_collider)
                                    
                                # Возвращаем позицию коллайдера в исходное состояние
                                obj.collider.position = original_position
                            except (AttributeError, TypeError) as e:
                                # В случае ошибки считаем, что объект не в фокусе
                                in_bounds = False
                            
                            if in_bounds and ui_element.on_click(scrolled_pos):
                                return True
                        elif ui_element.on_click(scrolled_pos):  # Если нет коллайдера, просто проверяем UI элемент
                            return True
            
            # Для совместимости также проверяем по стандартному списку
            for item in self.save_items:
                if self._is_item_visible(item) and item.on_click(scrolled_pos):
                    return True
        
        # Для полной совместимости проверяем и стандартным методом
        return super().on_click(pos)
    
    def select_save_game(self, save_info):
        """
        Обработчик выбора сохраненной игры.
        
        Args:
            save_info (dict): Информация о выбранной сохраненной игре.
        """
        if self.on_load_game:
            # Передаем оригинальные данные сохранения
            # Не запускаем анимацию перехода здесь, она будет запущена в UIManager
            self.on_load_game(save_info["raw_data"])
    
    def update(self, mouse_pos: Vector2):
        """
        Обновляет состояние всех элементов меню.
        
        Args:
            mouse_pos (Vector2): Текущая позиция мыши.
        """
        # Сначала рассчитываем максимальную прокрутку, если есть элементы сохранений
        if self.save_items:
            last_item = self.save_items[-1]
            last_item_y = getattr(last_item, 'original_y', last_item.y)
            max_y = last_item_y + last_item.height + 70  # Добавляем увеличенный отступ снизу
            visible_height = self.screen_height - 120  # Уменьшаем отступ сверху для большей области
            self.max_scroll = max(0, max_y - visible_height)
            
        # Обновляем анимацию перехода
        delta_time = pr.get_frame_time()
        self.transition.update(delta_time)
        
        # Обновляем анимацию заголовка
        self.title["animation_time"] += delta_time
        self.title["glow_factor"] = (1.0 + 0.2 * random.random() + 
                                    0.3 * abs(random.random() - 0.5))
        
        # Обрабатываем колесо мыши для прокрутки списка сохранений
        wheel_move = pr.get_mouse_wheel_move()
        if wheel_move != 0 and len(self.save_items) > 0:
            # Увеличиваем эффект от колесика мыши для более быстрой прокрутки
            effective_wheel_move = wheel_move * 1.5  # Усиливаем эффект прокрутки
            
            # Прокручиваем список сохранений с увеличенной скоростью
            self.scroll_offset -= effective_wheel_move * self.scroll_speed
            
            # Добавим еще одно вычисление максимальной прокрутки для уверенности
            if self.save_items:
                last_item = self.save_items[-1]
                last_item_y = getattr(last_item, 'original_y', last_item.y)
                max_y = last_item_y + last_item.height + 70  # Еще больший отступ снизу
                visible_height = self.screen_height - 120
                self.max_scroll = max(0, max_y - visible_height)
                # Удаляем отладочное сообщение для чистоты вывода
            
            # Ограничиваем прокрутку, но позволяем небольшое переполнение для лучшего UX
            self.scroll_offset = max(0, min(self.max_scroll + 10, self.scroll_offset))
            
            # Применяем прокрутку к элементам сохранений
            self._apply_scroll()
        
        # Обновляем элементы UI только если анимация перехода не активна
        if not self.transition.active:
            # Оптимизированное обновление через сцену - сначала обычные кнопки
            for idx in self.scene.uiobjects.z_index_sorted:
                obj = self.scene.uiobjects.objects[idx]
                if obj.is_active and obj.check_tag("button") and hasattr(obj, 'ui_element'):
                    # Безопасное получение ui_element
                    ui_element = getattr(obj, 'ui_element', None)
                    if ui_element is not None and hasattr(ui_element, 'update') and callable(ui_element.update):
                        ui_element.update(mouse_pos)
            
            # Затем элементы сохранений с учетом прокрутки
            scrolled_mouse_pos = Vector2(mouse_pos.x, mouse_pos.y + self.scroll_offset)
            
            # Оптимизированное обновление элементов сохранений
            for idx in self.scene.uiobjects.z_index_sorted:
                obj = self.scene.uiobjects.objects[idx]
                if obj.is_active and obj.check_tag("save_item") and hasattr(obj, 'ui_element'):
                    # Безопасное получение ui_element
                    ui_element = getattr(obj, 'ui_element', None)
                    if ui_element is not None and self._is_item_visible(ui_element) and hasattr(ui_element, 'update') and callable(ui_element.update):
                        # Обновляем только если элемент виден в окне прокрутки
                        ui_element.update(scrolled_mouse_pos)
            
            # Для совместимости также обновляем по стандартному списку
            # Обновляем только кнопки (не элементы сохранений)
            for element in self.elements:
                if hasattr(element, 'update') and not isinstance(element, SaveGameItem):
                    element.update(mouse_pos)
            
            # Отдельно обновляем элементы сохранений с учетом проверки видимости
            for item in self.save_items:
                if self._is_item_visible(item) and hasattr(item, 'update') and callable(item.update):
                    item.update(scrolled_mouse_pos)
        
        # Обновляем звезды
        for star in self.stars:
            star["y"] += star["speed"] * delta_time
            if star["y"] > self.screen_height:
                star["y"] = 0
                star["x"] = random.randint(0, self.screen_width)
    
    def _is_item_visible(self, item):
        """
        Проверяет, виден ли элемент в текущей области прокрутки.
        
        Args:
            item: Элемент для проверки видимости.
            
        Returns:
            bool: True если элемент виден, False в противном случае.
        """
        # Проверяем корректность входных данных
        if item is None:
            return False
            
        # Проверка наличия необходимых атрибутов
        if not hasattr(item, 'y') or not hasattr(item, 'height'):
            return False
            
        # Верхняя и нижняя границы видимой области
        visible_top = self.scroll_offset
        visible_bottom = visible_top + self.screen_height - 150
        
        # Верхняя и нижняя границы элемента
        # Обеспечиваем, что original_y существует
        if not hasattr(item, 'original_y'):
            # Безопасно устанавливаем original_y
            try:
                item.original_y = item.y
            except AttributeError:
                return False
        
        # Получаем границы элемента 
        try:
            item_top = item.original_y
            item_bottom = item_top + item.height
        except AttributeError:
            return False
        
        # Проверяем перекрытие
        return item_bottom > visible_top and item_top < visible_bottom
    
    def _apply_scroll(self):
        """
        Применяет текущую прокрутку к элементам сохранений.
        """
        # Для всех элементов в стандартном списке
        for item in self.save_items:
            # Сохраняем исходную позицию, если она еще не сохранена
            if not hasattr(item, 'original_y'):
                item.original_y = item.y
            
            # Применяем прокрутку к UI элементу
            item.y = item.original_y - self.scroll_offset
        
        # Обновляем позиции коллайдеров в GameObjects сцены
        for idx in self.scene.uiobjects.z_index_sorted:
            obj = self.scene.uiobjects.objects[idx]
            if obj.is_active and obj.check_tag("save_item") and hasattr(obj, 'ui_element'):
                # Безопасное получение ui_element
                ui_element = getattr(obj, 'ui_element', None)
                try:
                    if ui_element is not None and hasattr(ui_element, 'original_y') and obj.collider is not None and hasattr(obj.collider, 'position'):
                        # Получаем оригинальную позицию
                        original_x = obj.collider.position.x
                        original_y = ui_element.original_y
                        
                        # Применяем прокрутку к коллайдеру
                        obj.collider.position = Vector2(original_x, original_y - self.scroll_offset)
                except (AttributeError, TypeError) as e:
                    # Логирование или пропуск ошибки
                    pass
    
    def draw(self, *args, **kwargs):
        """
        Отрисовывает меню продолжения игры.
        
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
        
        # Рисуем заголовок с эффектом свечения
        title_glow = int(35 * self.title["glow_factor"])
        title_color = (
            min(255, self.title["color"][0] + title_glow),
            min(255, self.title["color"][1] + title_glow),
            min(255, self.title["color"][2] + title_glow),
            self.title["color"][3]
        )
        
        pr.draw_text(
            self.title["text"],
            self.title["x"],
            self.title["y"],
            self.title["font_size"],
            pr.Color(*title_color)
        )
        
        # Если нет сохраненных игр, отображаем сообщение
        if not self.saved_games:
            no_saves_text = "Нет сохраненных игр"
            no_saves_font_size = 30
            no_saves_x = (self.screen_width - pr.measure_text(no_saves_text, no_saves_font_size)) // 2
            no_saves_y = self.screen_height // 2
            
            # Эффект мерцания для сообщения
            alpha = int(200 + 55 * abs(0.5 - (self.title["animation_time"] % 2) / 2))
            
            pr.draw_text(
                no_saves_text,
                no_saves_x,
                no_saves_y,
                no_saves_font_size,
                pr.Color(180, 180, 180, alpha)
            )
        
        # Сначала рисуем все элементы UI через обычный способ
        # Это обеспечивает обратную совместимость
        super().draw(*args, **kwargs)
        
        # При необходимости можно также отрисовать содержимое сцены
        # Это может быть полезно для отладки
        # self.scene.draw()
        
        # Рисуем полосу прокрутки, если есть что прокручивать
        if self.max_scroll > 0:
            scrollbar_width = 12  # Увеличенная ширина для лучшей видимости
            scrollbar_height = self.screen_height - 180  # Увеличенная область прокрутки
            scrollbar_x = self.screen_width - scrollbar_width - 15
            scrollbar_y = 100
            
            # Фон полосы прокрутки (темно-серый с большей прозрачностью)
            pr.draw_rectangle(
                scrollbar_x, scrollbar_y, 
                scrollbar_width, scrollbar_height, 
                (50, 50, 50, 150)
            )
            
            # Расчет позиции и размера ползунка
            visible_area_ratio = min(1.0, (self.screen_height - 150) / (self.max_scroll + self.screen_height - 150))
            scroll_ratio = self.scroll_offset / self.max_scroll if self.max_scroll > 0 else 0
            
            handle_height = max(40, scrollbar_height * visible_area_ratio)  # Увеличенная минимальная высота
            handle_y = scrollbar_y + (scrollbar_height - handle_height) * scroll_ratio
            
            # Рисуем ползунок (светлее и заметнее)
            # Используем напрямую прямоугольную функцию вместо синуса для упрощения
            glow_time = (self.title["animation_time"] * 2) % 2  # Цикл от 0 до 2
            glow_factor = 0.7 + 0.3 * (1.0 if glow_time < 1.0 else 2.0 - glow_time)
            pr.draw_rectangle(
                scrollbar_x, int(handle_y), 
                scrollbar_width, int(handle_height), 
                (int(180 * glow_factor), int(200 * glow_factor), int(220 * glow_factor), 180)
            )
            
            # Добавляем подсказку, если есть еще элементы для прокрутки вниз
            if self.scroll_offset < self.max_scroll - 5:
                hint_text = "↓ Прокрутите для просмотра всех сохранений ↓"
                hint_font_size = 18
                hint_width = pr.measure_text(hint_text, hint_font_size)
                hint_x = self.screen_width // 2 - hint_width // 2
                hint_y = self.screen_height - 40
                
                # Анимация пульсации для привлечения внимания - используем треугольную волну вместо синуса
                pulse_time = (self.title["animation_time"] * 3) % 2  # Цикл от 0 до 2
                pulse_value = 1.0 if pulse_time < 1.0 else 2.0 - pulse_time  # Треугольная волна от 0 до 1
                hint_alpha = int(180 + 75 * pulse_value)
                pr.draw_text(hint_text, hint_x, hint_y, hint_font_size, (200, 200, 220, hint_alpha))
        
        # Рисуем анимацию перехода поверх всего
        self.transition.draw(self.screen_width, self.screen_height)
