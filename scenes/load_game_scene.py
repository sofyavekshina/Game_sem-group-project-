"""
Сцена загрузки игры для StarMSHP.
Отображает список сохраненных игр, которые игрок может загрузить,
с возможностью прокрутки при большом количестве сохранений.
"""
import pyray
import random
import math
from typing import List, Tuple, Dict, Any, Optional
from scenes.scene_manager import Scene
from ui.ui import Button, UIParams, particle_system
from baselogic.save_system import SaveSystem, SavedGame

class SavedGameItem:
    """
    UI-представление сохраненной игры в меню загрузки игры.
    """
    def __init__(self, save: SavedGame, x: float, y: float, width: float, height: float, 
                 on_click_callback):
        """
        Инициализирует элемент сохраненной игры.
        
        :param save: Объект SavedGame, содержащий метаданные
        :param x: X-позиция элемента
        :param y: Y-позиция элемента
        :param width: Ширина элемента
        :param height: Высота элемента
        :param on_click_callback: Функция обратного вызова при нажатии на элемент
        """
        self.save = save
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.square_size = height  # Левый квадрат имеет тот же размер, что и высота
        self.on_click = on_click_callback
        self.hover = False
        self.hover_alpha = 0.0  # Для плавной анимации наведения
        
        # Цвета
        self.white_color = (255, 255, 255, 255)
        self.gray_color = (150, 150, 150, 255)
        self.hover_color = (50, 50, 50, 255)
        
    def contains_point(self, point: Tuple[float, float]) -> bool:
        """
        Проверяет, находится ли точка внутри этого элемента.
        
        :param point: Кортеж (x, y), представляющий точку
        :return: True, если точка внутри, иначе False
        """
        return (point[0] >= self.x and point[0] <= self.x + self.width and
                point[1] >= self.y and point[1] <= self.y + self.height)
                
    def handle_click(self, point: Tuple[float, float]) -> bool:
        """
        Обрабатывает клик мыши в данной точке.
        
        :param point: Кортеж (x, y), представляющий позицию клика мыши
        :return: True, если элемент был нажат, иначе False
        """
        if self.contains_point(point):
            # Создаем эффект частиц при нажатии
            for _ in range(15):  # Больше частиц для эффекта нажатия
                # Создаем частицы в случайных местах вокруг точки клика
                rand_x = point[0] + random.uniform(-50, 50)
                rand_y = point[1] + random.uniform(-50, 50)
                
                # Создаем яркий всплеск частиц
                particle_color = (255, 255, 255, 200)  # Белый с высокой непрозрачностью
                
                # Создаем всплески частиц, которые разлетаются во все стороны
                particle_system.create_particles_burst(
                    rand_x, rand_y,
                    particle_color,
                    count=1,
                    speed_min=30.0,
                    speed_max=100.0,
                    lifetime_min=0.3,
                    lifetime_max=0.8,
                    size_min=1.0,
                    size_max=3.0
                )
            
            self.on_click(self.save)
            return True
        return False
        
    def update(self, delta_time: float, mouse_pos: Tuple[float, float]) -> None:
        """
        Обновляет состояние элемента сохраненной игры.
        
        :param delta_time: Время, прошедшее с последнего кадра
        :param mouse_pos: Текущая позиция мыши
        """
        # Проверяем, было ли изменено состояние наведения
        was_hover = self.hover
        
        # Обновляем состояние наведения
        self.hover = self.contains_point(mouse_pos)
        
        # Если мышь только что наведена на элемент, создаем небольшой эффект частиц
        if self.hover and not was_hover:
            # Создаем несколько частиц на краях элемента
            for _ in range(5):
                # Случайная позиция по краю элемента
                rand_edge = random.randint(0, 3)  # 0: верх, 1: право, 2: низ, 3: лево
                
                if rand_edge == 0:  # Верхняя грань
                    rand_x = self.x + random.uniform(0, self.width)
                    rand_y = self.y
                elif rand_edge == 1:  # Правая грань
                    rand_x = self.x + self.width
                    rand_y = self.y + random.uniform(0, self.height)
                elif rand_edge == 2:  # Нижняя грань
                    rand_x = self.x + random.uniform(0, self.width)
                    rand_y = self.y + self.height
                else:  # Левая грань
                    rand_x = self.x
                    rand_y = self.y + random.uniform(0, self.height)
                
                # Создаем мягкие частицы
                particle_system.create_particles_burst(
                    rand_x, rand_y,
                    (200, 200, 255, 150),  # Светло-голубой
                    count=1,
                    speed_min=20.0,
                    speed_max=60.0,
                    lifetime_min=0.3,
                    lifetime_max=0.7,
                    size_min=1.0,
                    size_max=2.0
                )
        
        # Плавная анимация наведения
        hover_target = 1.0 if self.hover else 0.0
        self.hover_alpha = pyray.lerp(self.hover_alpha, hover_target, delta_time * 10)
        
    def draw(self) -> None:
        """
        Отрисовывает элемент сохраненной игры.
        """
        # Отрисовываем фон при наведении
        if self.hover_alpha > 0.01:
            hover_alpha = int(self.hover_alpha * 40)
            hover_color = (self.hover_color[0], self.hover_color[1], self.hover_color[2], hover_alpha)
            pyray.draw_rectangle(int(self.x), int(self.y), int(self.width), int(self.height), 
                               hover_color)
        
        # Отрисовываем контур (белый прямоугольник без заливки)
        pyray.draw_rectangle_lines(int(self.x), int(self.y), int(self.width), int(self.height), 
                                 self.white_color)
        
        # Отрисовываем разделительную линию между квадратом и информационной секцией
        square_x_end = self.x + self.square_size
        pyray.draw_line(int(square_x_end), int(self.y), int(square_x_end), 
                       int(self.y + self.height), self.white_color)
        
        # Отрисовываем информацию об игре в правой секции
        info_x = self.x + self.square_size + 10  # отступ 10px
        
        # Название игры (белое, крупнее)
        name_y = self.y + 15
        pyray.draw_text(self.save.name, int(info_x), int(name_y), 20, self.white_color)
        
        # Дата создания (серая, меньше)
        date_y = name_y + 25
        date_str = f"Создано: {self.save.format_date()}"
        pyray.draw_text(date_str, int(info_x), int(date_y), 14, self.gray_color)
        
        # Время игры (серое, меньше)
        time_y = date_y + 20
        time_str = f"Время игры: {self.save.format_play_time()}"
        pyray.draw_text(time_str, int(info_x), int(time_y), 14, self.gray_color)


class LoadGameScene(Scene):
    """
    Сцена для загрузки сохраненных игр, с возможностью прокрутки при большом количестве сохранений.
    """
    def __init__(self, scene_manager):
        """
        Инициализирует сцену загрузки игры.
        """
        super().__init__(scene_manager)
        self.title_text = "Загрузка игры"
        self.title_font_size = 50
        self.save_system = SaveSystem()
        self.saved_game_items = []
        self.back_button = None
        
        # Параметры прокрутки
        self.scroll_offset_y = 0.0  # Текущее смещение прокрутки
        self.scroll_speed = 300.0   # Скорость прокрутки (пикселей в секунду)
        self.scroll_area_height = 0  # Высота всех элементов вместе
        self.visible_area_height = 0  # Высота видимой области
        self.max_scroll_offset = 0   # Максимальное смещение прокрутки
        self.is_scrollable = False   # Нужна ли прокрутка
        self.scroll_bar_visible = False  # Видимость полосы прокрутки
        self.scroll_bar_width = 10   # Ширина полосы прокрутки
        self.scroll_bar_color = (150, 150, 150, 150)  # Цвет полосы прокрутки
        self.scroll_handle_color = (200, 200, 200, 200)  # Цвет ползунка прокрутки
        
        # Состояние перетаскивания полосы прокрутки
        self.is_scrollbar_dragging = False
        self.drag_start_y = 0
        self.drag_start_offset = 0
        
    def initialize(self):
        """
        Инициализирует сцену загрузки игры со списком сохраненных игр.
        """
        screen_width, screen_height = self.scene_manager.get_screen_dimensions()
        
        # Цвета
        white_color = (255, 255, 255, 255)
        
        # Вычисляем позицию заголовка
        title_width = pyray.measure_text(self.title_text, self.title_font_size)
        title_x = (screen_width - title_width) // 2
        title_y = 50
        
        # Сохраняем позицию заголовка
        self.title_x = title_x
        self.title_y = title_y
        
        # Загружаем сохраненные игры
        self._load_saved_games()
        
        # Создаем кнопку "Назад" внизу
        button_width = 200
        button_height = 50
        button_x = (screen_width - button_width) // 2
        button_y = screen_height - button_height - 50  # 50px от низа
        
        self.back_button = Button(
            UIParams(button_x, button_y, button_width, button_height),
            "Назад",
            20,
            white_color,
            white_color,
            2,
            lambda: self.scene_manager.set_active_scene("main_menu")
        )
    
    def _load_saved_games(self):
        """
        Загружает сохраненные игры с диска и создает UI-элементы для них,
        с учетом системы прокрутки.
        """
        screen_width, screen_height = self.scene_manager.get_screen_dimensions()
        
        # Очищаем существующие элементы
        self.saved_game_items = []
        
        # Получаем сохраненные игры
        saves = self.save_system.get_all_saves()
        
        # Если нет сохранений, нечего отображать
        if not saves:
            return
            
        # Вычисляем размеры для элементов сохраненных игр
        item_width = min(600, screen_width - 100)  # Максимальная ширина 600px или ширина экрана - 100px
        item_height = 80
        item_spacing = 15
        
        # Определяем видимую область для списка сохранений (между заголовком и кнопкой "Назад")
        title_height = self.title_font_size + 20  # Высота заголовка + отступ
        title_bottom = self.title_y + title_height
        
        # Высота области для отображения элементов (от нижней части заголовка до верхней части кнопки назад)
        button_top = screen_height - 50 - 50  # Высота - отступ снизу - высота кнопки
        self.visible_area_height = button_top - title_bottom - 40  # 40px отступ сверху и снизу
        
        # Общая высота всех элементов
        self.scroll_area_height = len(saves) * item_height + (len(saves) - 1) * item_spacing
        
        # Проверяем, нужна ли прокрутка
        self.is_scrollable = self.scroll_area_height > self.visible_area_height
        
        # Устанавливаем отображение полосы прокрутки, если нужна прокрутка
        self.scroll_bar_visible = self.is_scrollable
        
        # Вычисляем максимальное смещение прокрутки
        self.max_scroll_offset = max(0, self.scroll_area_height - self.visible_area_height)
        
        # Сбрасываем смещение прокрутки, если оно больше максимального
        self.scroll_offset_y = min(self.scroll_offset_y, self.max_scroll_offset)
        
        # Начальная Y-позиция для списка (учитывая заголовок)
        start_y = title_bottom + 20  # 20px отступ от заголовка
        
        # Создаем элемент для каждой сохраненной игры
        for i, save in enumerate(saves):
            item_x = (screen_width - item_width) // 2
            # Позиция Y учитывает смещение прокрутки
            item_y = start_y + i * (item_height + item_spacing)
            
            item = SavedGameItem(
                save,
                item_x,
                item_y,
                item_width,
                item_height,
                lambda s=save: self._load_game(s)  # Нужна лямбда с аргументом по умолчанию для захвата текущего save
            )
            
            self.saved_game_items.append(item)
    
    def _load_game(self, save: SavedGame):
        """
        Загружает выбранную игру.
        
        :param save: SavedGame для загрузки
        """
        print(f"Загрузка игры: {save.name} (ID: {save.save_id})")
        
        # Устанавливаем активную сцену на игровую сцену
        self.scene_manager.set_active_scene("game")
        
        # Получаем ссылку на активную сцену (которая теперь должна быть игровой сценой)
        game_scene = self.scene_manager.active_scene
        
        # Загружаем состояние игры в игровую сцену
        if hasattr(game_scene, 'load_game_state'):
            game_scene.load_game_state(save.save_id)
    
    def handle_input(self):
        """
        Обрабатывает пользовательский ввод для сцены загрузки игры,
        включая прокрутку колесиком мыши и перетаскивание полосы прокрутки.
        """
        mouse_pos = pyray.get_mouse_position()
        mouse_pos_tuple = (mouse_pos.x, mouse_pos.y)
        screen_width, _ = self.scene_manager.get_screen_dimensions()
        
        # Обработка клика левой кнопкой мыши
        if pyray.is_mouse_button_pressed(pyray.MOUSE_BUTTON_LEFT):
            # Проверка клика по полосе прокрутки
            if self.is_scrollable and self.scroll_bar_visible:
                scroll_bar_x = screen_width - 20 - self.scroll_bar_width
                scroll_bar_y = self.title_y + self.title_font_size + 20
                scroll_bar_height = self.visible_area_height
                
                # Проверяем клик по полосе прокрутки
                if (scroll_bar_x <= mouse_pos.x <= scroll_bar_x + self.scroll_bar_width and
                    scroll_bar_y <= mouse_pos.y <= scroll_bar_y + scroll_bar_height):
                    # Начинаем перетаскивание
                    self.is_scrollbar_dragging = True
                    self.drag_start_y = mouse_pos.y
                    self.drag_start_offset = self.scroll_offset_y
            
            # Если не перетаскиваем полосу прокрутки, проверяем другие элементы
            if not self.is_scrollbar_dragging:
                # Проверяем кнопку "Назад"
                if self.back_button:
                    self.back_button.handle_click(mouse_pos_tuple)
                    
                # Проверяем элементы сохраненных игр
                # Создаем смещенную позицию мыши для проверки элементов с учетом прокрутки
                scrolled_mouse_pos = (mouse_pos_tuple[0], mouse_pos_tuple[1] + self.scroll_offset_y)
                
                visible_area_y_start = self.title_y + self.title_font_size + 20
                visible_area_y_end = visible_area_y_start + self.visible_area_height
                
                for item in self.saved_game_items:
                    # Проверяем, находится ли элемент в видимой области
                    if (item.y - self.scroll_offset_y + item.height > visible_area_y_start and 
                        item.y - self.scroll_offset_y < visible_area_y_end):
                        # Создаем эффект смещения при проверке клика
                        adjusted_item_y = item.y - self.scroll_offset_y
                        if self.contains_point_with_offset(mouse_pos_tuple, item, adjusted_item_y):
                            if item.handle_click(mouse_pos_tuple):
                                break  # Останавливаемся после первого совпадения
                    
        # Обработка отпускания левой кнопки мыши
        if pyray.is_mouse_button_released(pyray.MOUSE_BUTTON_LEFT):
            self.is_scrollbar_dragging = False
            
        # Обработка колесика мыши для прокрутки
        if self.is_scrollable:
            wheel_move = pyray.get_mouse_wheel_move()
            if wheel_move != 0:
                # Прокручиваем список (отрицательное значение - вниз, положительное - вверх)
                self.scroll_offset_y -= wheel_move * 30  # Скорость прокрутки колесиком
                
                # Ограничиваем прокрутку
                self.scroll_offset_y = max(0, min(self.scroll_offset_y, self.max_scroll_offset))
                
    def contains_point_with_offset(self, point: Tuple[float, float], item: SavedGameItem, 
                                  adjusted_y: float) -> bool:
        """
        Проверяет, содержит ли элемент сохраненной игры указанную точку с учетом прокрутки.
        
        :param point: Координаты точки (x, y)
        :param item: Элемент сохраненной игры
        :param adjusted_y: Скорректированная Y-координата с учетом прокрутки
        :return: True, если точка находится в пределах элемента, иначе False
        """
        return (item.x <= point[0] <= item.x + item.width and
                adjusted_y <= point[1] <= adjusted_y + item.height)
    
    def update(self, delta_time: float):
        """
        Обновляет логику сцены загрузки игры, обработку прокрутки и эффекты частиц.
        """
        mouse_pos = pyray.get_mouse_position()
        mouse_pos_tuple = (mouse_pos.x, mouse_pos.y)
        
        # Обрабатываем перетаскивание полосы прокрутки
        if self.is_scrollbar_dragging and pyray.is_mouse_button_down(pyray.MOUSE_BUTTON_LEFT):
            # Вычисляем новое смещение прокрутки на основе движения мыши
            delta_y = mouse_pos.y - self.drag_start_y
            scroll_ratio = self.scroll_area_height / self.visible_area_height
            
            # Перемещаем прокрутку на основе движения мыши, умноженного на соотношение высот
            self.scroll_offset_y = self.drag_start_offset + delta_y * scroll_ratio
            
            # Ограничиваем прокрутку
            self.scroll_offset_y = max(0, min(self.scroll_offset_y, self.max_scroll_offset))
        
        # Обновляем кнопку "Назад"
        if self.back_button:
            self.back_button.update(delta_time)
            
        # Обновляем только видимые элементы сохраненных игр
        visible_area_y_start = self.title_y + self.title_font_size + 20
        visible_area_y_end = visible_area_y_start + self.visible_area_height
        
        scrolled_mouse_pos = (mouse_pos_tuple[0], mouse_pos_tuple[1] + self.scroll_offset_y)
        
        for item in self.saved_game_items:
            # Проверяем, находится ли элемент в видимой области
            if (item.y - self.scroll_offset_y + item.height > visible_area_y_start and 
                item.y - self.scroll_offset_y < visible_area_y_end):
                # Отправляем смещенную позицию мыши для правильного обнаружения наведения
                adjusted_mouse_pos = (mouse_pos_tuple[0], mouse_pos_tuple[1] + self.scroll_offset_y)
                item.update(delta_time, adjusted_mouse_pos)
            
        # Обновляем систему частиц
        particle_system.update(delta_time)
        
        # Изредка создаем частицы около заголовка для декоративного эффекта
        if random.random() < 0.02:  # 2% шанс за кадр
            title_width = pyray.measure_text(self.title_text, self.title_font_size)
            # Создаем случайную позицию около заголовка
            rand_x = self.title_x + random.uniform(0, title_width)
            rand_y = self.title_y + random.uniform(-5, self.title_font_size + 5)
            
            # Создаем мерцающую частицу
            particle_system.create_particles_burst(
                rand_x, rand_y,
                (255, 255, 255, 150),  # Полупрозрачный белый
                count=1,
                speed_min=5.0,
                speed_max=15.0,
                lifetime_min=0.5,
                lifetime_max=1.2,
                size_min=1.0,
                size_max=2.0
            )
    
    def draw(self):
        """
        Отрисовывает сцену загрузки игры, включая прокручиваемый список сохранений,
        полосу прокрутки и эффекты частиц.
        """
        screen_width, screen_height = self.scene_manager.get_screen_dimensions()
        
        # Очищаем фон черным цветом
        pyray.clear_background((0, 0, 0, 255))  # ЧЕРНЫЙ
        
        # Отрисовываем частицы в фоне
        particle_system.draw()
        
        # Отрисовываем заголовок
        pyray.draw_text(
            self.title_text,
            self.title_x,
            self.title_y,
            self.title_font_size,
            (255, 255, 255, 255)  # БЕЛЫЙ
        )
        
        # Выводим сообщение, если нет сохраненных игр
        if not self.saved_game_items:
            message = "Сохраненные игры не найдены"
            message_width = pyray.measure_text(message, 24)
            message_x = (screen_width - message_width) // 2
            message_y = screen_height // 2
            
            pyray.draw_text(
                message,
                message_x,
                message_y,
                24,
                (150, 150, 150, 255)  # СЕРЫЙ
            )
        else:
            # Вычисляем границы видимой области
            visible_area_y_start = self.title_y + self.title_font_size + 20
            visible_area_y_end = visible_area_y_start + self.visible_area_height
            
            # Отрисовываем рамку для видимой области
            if self.is_scrollable:
                pyray.draw_rectangle_lines(
                    int((screen_width - 600) // 2 - 5),
                    int(visible_area_y_start - 5),
                    610,  # Ширина рамки чуть больше элементов
                    int(self.visible_area_height + 10),
                    (50, 50, 50, 100)  # Полупрозрачная серая рамка
                )
            
            # Создаем область отсечения для видимой части списка
            pyray.begin_scissor_mode(
                int((screen_width - 620) // 2),
                int(visible_area_y_start),
                620,  # Немного шире, чем элементы
                int(self.visible_area_height)
            )
            
            # Отрисовываем только видимые элементы сохраненных игр
            for item in self.saved_game_items:
                # Вычисляем смещенную Y-позицию для отрисовки
                adjusted_y = item.y - self.scroll_offset_y
                
                # Проверяем, находится ли элемент в видимой области
                if (adjusted_y + item.height > visible_area_y_start and 
                    adjusted_y < visible_area_y_end):
                    # Временно обновляем позицию элемента для отрисовки
                    original_y = item.y
                    item.y = adjusted_y
                    
                    # Отрисовываем элемент
                    item.draw()
                    
                    # Восстанавливаем оригинальную позицию
                    item.y = original_y
            
            # Завершаем отсечение
            pyray.end_scissor_mode()
            
            # Отрисовываем полосу прокрутки, если нужна прокрутка
            if self.scroll_bar_visible:
                scroll_bar_x = screen_width - 20 - self.scroll_bar_width
                scroll_bar_y = visible_area_y_start
                scroll_bar_height = self.visible_area_height
                
                # Фон полосы прокрутки
                pyray.draw_rectangle(
                    int(scroll_bar_x),
                    int(scroll_bar_y),
                    int(self.scroll_bar_width),
                    int(scroll_bar_height),
                    self.scroll_bar_color
                )
                
                # Ползунок полосы прокрутки
                if self.max_scroll_offset > 0:
                    handle_height = max(30, scroll_bar_height * (self.visible_area_height / self.scroll_area_height))
                    handle_position = scroll_bar_y + (self.scroll_offset_y / self.max_scroll_offset) * (scroll_bar_height - handle_height)
                    
                    pyray.draw_rectangle(
                        int(scroll_bar_x),
                        int(handle_position),
                        int(self.scroll_bar_width),
                        int(handle_height),
                        self.scroll_handle_color
                    )
        
        # Отрисовываем кнопку "Назад"
        if self.back_button:
            self.back_button.draw()
            
        # Если есть подсказка для пользователя о прокрутке, отрисовываем ее
        if self.is_scrollable:
            hint_text = "Используйте колесико мыши для прокрутки"
            hint_font_size = 14
            hint_width = pyray.measure_text(hint_text, hint_font_size)
            hint_x = (screen_width - hint_width) // 2
            hint_y = screen_height - 30  # Под кнопкой "Назад"
            
            pyray.draw_text(
                hint_text,
                hint_x,
                hint_y,
                hint_font_size,
                (120, 120, 120, 200)  # Полупрозрачный серый
            )