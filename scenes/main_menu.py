from scenes.scene_manager import Scene
import pyray
import math
import random
from ui.ui import Button, UIParams, particle_system

class MainMenuScene(Scene):
    """
    Сцена главного меню для игры StarMSHP.
    """
    def __init__(self, scene_manager):
        super().__init__(scene_manager)
        self.buttons = []
        self.title_text = "StarMSHP"
        self.title_font_size = 60
        
    def initialize(self):
        """
        Инициализирует сцену главного меню с кнопками и элементами интерфейса.
        """
        screen_width, screen_height = self.scene_manager.get_screen_dimensions()
        
        # Получаем пользовательский шрифт из менеджера сцен
        self.custom_font = self.scene_manager.get_font()
        
        # Цвета
        white_color = (255, 255, 255, 255)  # БЕЛЫЙ
        
        # Размеры кнопок
        button_width = 200
        button_height = 50
        button_x = (screen_width - button_width) // 2
        button_spacing = 20
        
        # Вычисляем вертикальную позицию для первой кнопки
        # Центрируем кнопки вертикально на основе общей высоты, которую они будут занимать
        num_buttons = 4  # Новая игра, Продолжить игру, Настройки, Выход
        total_buttons_height = num_buttons * button_height + (num_buttons - 1) * button_spacing
        first_button_y = (screen_height - total_buttons_height) // 2 + 50  # +50 для учета места для заголовка
        
        # Размеры текста заголовка для позиционирования
        if self.custom_font:
            # Для пользовательского шрифта используем другой метод измерения текста
            text_size = pyray.measure_text_ex(self.custom_font, self.title_text, self.title_font_size, 1.0)
            title_width = text_size.x
        else:
            title_width = pyray.measure_text(self.title_text, self.title_font_size)
            
        title_x = (screen_width - title_width) // 2
        title_y = first_button_y - 100  # Позиционируем заголовок над кнопками
        
        # Создаем кнопки
        # Кнопка "Новая игра"
        start_game_button = Button(
            UIParams(button_x, first_button_y, button_width, button_height),
            "New Game",
            20,
            white_color,
            white_color,
            2,
            lambda: self.scene_manager.set_active_scene("game"),
            self.custom_font
        )
        self.buttons.append(start_game_button)
        
        # Кнопка "Продолжить игру" (новая)
        continue_y = first_button_y + button_height + button_spacing
        continue_button = Button(
            UIParams(button_x, continue_y, button_width, button_height),
            "Continue Game",
            20,
            white_color,
            white_color,
            2,
            lambda: self.scene_manager.set_active_scene("load_game"),  # Теперь переходит к загрузке игры
            self.custom_font
        )
        self.buttons.append(continue_button)
        
        # Кнопка "Настройки"
        settings_y = continue_y + button_height + button_spacing
        settings_button = Button(
            UIParams(button_x, settings_y, button_width, button_height),
            "Settings",
            20,
            white_color,
            white_color,
            2,
            lambda: self.scene_manager.set_active_scene("settings"),
            self.custom_font
        )
        self.buttons.append(settings_button)
        
        # Кнопка "Выход"
        exit_y = settings_y + button_height + button_spacing
        exit_button = Button(
            UIParams(button_x, exit_y, button_width, button_height),
            "Exit",
            20,
            white_color,
            white_color,
            2,
            lambda: pyray.close_window(),
            self.custom_font
        )
        self.buttons.append(exit_button)
        
        # Сохраняем позицию заголовка
        self.title_x = title_x
        self.title_y = title_y
        
    def handle_input(self):
        """
        Обрабатывает пользовательский ввод для сцены главного меню.
        """
        # Проверяем клики мыши по кнопкам
        if pyray.is_mouse_button_pressed(pyray.MOUSE_BUTTON_LEFT):
            mouse_pos = pyray.get_mouse_position()
            for button in self.buttons:
                button.handle_click((mouse_pos.x, mouse_pos.y))
    
    def update(self, delta_time: float):
        """
        Обновляет логику главного меню, включая анимацию кнопок и эффекты частиц.
        """
        # Обновляем анимации кнопок
        for button in self.buttons:
            button.update(delta_time)
            
        # Обновляем систему частиц
        particle_system.update(delta_time)
        
        # Регулярно создаем частицы вокруг заголовка для более интенсивного декоративного эффекта
        # Увеличиваем шанс появления частиц для более насыщенного эффекта
        if random.random() < 0.15:  # 15% шанс за кадр (в 3 раза больше)
            # Измеряем ширину текста в зависимости от того, какой шрифт используется
            if self.custom_font:
                text_size = pyray.measure_text_ex(self.custom_font, self.title_text, self.title_font_size, 1.0)
                title_width = text_size.x
            else:
                title_width = pyray.measure_text(self.title_text, self.title_font_size)
                
            title_center_x = self.title_x + title_width / 2
            title_center_y = self.title_y + self.title_font_size / 2
            
            # Случайное положение вокруг заголовка - расширяем диапазон
            offset_x = random.randint(-120, 120)
            offset_y = random.randint(-30, 30)
            
            # Создаем основные частицы, дрейфующие вокруг заголовка
            # С более длительным временем жизни и большим количеством
            particle_system.create_particles_burst(
                title_center_x + offset_x, 
                title_center_y + offset_y,
                (200, 200, 255, 100),  # Полупрозрачный голубоватый цвет
                count=2,  # Увеличиваем количество частиц
                speed_min=3.0,  # Делаем движение более плавным
                speed_max=12.0,
                lifetime_min=2.0,  # Увеличиваем время жизни для большей заметности
                lifetime_max=5.0,
                size_min=1.0,
                size_max=2.5  # Слегка увеличиваем максимальный размер
            )
            
            # Добавляем иногда (20% от всех случаев) более яркие частицы
            if random.random() < 0.2:
                bright_offset_x = random.randint(-80, 80)
                bright_offset_y = random.randint(-20, 20)
                
                particle_system.create_particles_burst(
                    title_center_x + bright_offset_x, 
                    title_center_y + bright_offset_y,
                    (255, 255, 255, 150),  # Более яркий и заметный цвет
                    count=1,
                    speed_min=2.0,
                    speed_max=8.0,
                    lifetime_min=0.5,
                    lifetime_max=1.5,
                    size_min=1.5,
                    size_max=3.0
                )
        
    def draw(self):
        """
        Отрисовывает сцену главного меню с анимированными эффектами частиц.
        """
        # Очищаем фон черным цветом
        pyray.clear_background((0, 0, 0, 255))  # ЧЕРНЫЙ
        
        # Сначала отрисовываем частицы фона
        particle_system.draw()
        
        # Отрисовываем заголовок
        if self.custom_font:
            # Используем пользовательский шрифт для заголовка
            spacing = 1.0
            pyray.draw_text_ex(
                self.custom_font,
                self.title_text,
                pyray.Vector2(self.title_x, self.title_y),
                self.title_font_size,
                spacing,
                (255, 255, 255, 255)  # БЕЛЫЙ
            )
        else:
            # Используем стандартный шрифт, если пользовательский не доступен
            pyray.draw_text(
                self.title_text,
                self.title_x,
                self.title_y,
                self.title_font_size,
                (255, 255, 255, 255)  # БЕЛЫЙ
            )
        
        # Отрисовываем все кнопки
        for button in self.buttons:
            button.draw()
