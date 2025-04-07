from scenes.scene_manager import Scene
import pyray
import datetime
import random
from ui.ui import Button, UIParams, particle_system
from baselogic.save_system import SaveSystem

class GameScene(Scene):
    """
    Основная игровая сцена для игры StarMSHP.
    """
    def __init__(self, scene_manager):
        super().__init__(scene_manager)
        self.buttons = []
        self.save_system = SaveSystem()
        self.game_name = "StarMSHP Game"
        self.start_time = datetime.datetime.now()
        self.play_time = 0.0  # Отслеживаем время игры в секундах
        self.loaded_save_id = None  # Отслеживаем, играем ли мы в загруженную игру
        
    def initialize(self):
        """
        Инициализирует игровую сцену с элементами пользовательского интерфейса.
        """
        screen_width, screen_height = self.scene_manager.get_screen_dimensions()
        
        # Цвета
        white_color = (255, 255, 255, 255)
        
        # Добавляем кнопку меню для возврата в главное меню
        menu_button = Button(
            UIParams(20, 20, 100, 40),
            "Menu",
            18,
            white_color,
            white_color,
            2,
            lambda: self.scene_manager.set_active_scene("main_menu")
        )
        self.buttons.append(menu_button)
        
        # Добавляем кнопку сохранения
        save_button = Button(
            UIParams(130, 20, 100, 40),
            "Save",
            18,
            white_color,
            white_color,
            2,
            lambda: self._save_game()
        )
        self.buttons.append(save_button)
        
        # Сбрасываем таймер игровой сессии
        self.start_time = datetime.datetime.now()
        self.play_time = 0.0
        
        # Здесь бы происходила инициализация игры
        
    def _save_game(self):
        """
        Сохраняет текущее состояние игры.
        """
        # Здесь бы мы собирали все игровое состояние для сохранения
        game_data = {
            "player_position": [400, 300],  # Пример данных (было бы актуальное состояние игры)
            "score": 1250,                  # Пример данных
            "level": 2                      # Пример данных
        }
        
        # Вычисляем общее время игры
        current_session_time = (datetime.datetime.now() - self.start_time).total_seconds()
        total_play_time = self.play_time + current_session_time
        
        # Сохраняем игру
        saved_game = self.save_system.save_game(
            name=self.game_name,
            game_data=game_data,
            play_time=total_play_time
        )
        
        print(f"Игра сохранена: {saved_game.name} (ID: {saved_game.save_id})")
        
    def load_game_state(self, save_id):
        """
        Загружает игру из указанного сохранения.
        
        :param save_id: ID сохранения для загрузки
        """
        try:
            # Загружаем игровые данные
            game_data = self.save_system.load_game(save_id)
            
            # Получаем метаданные сохранения для получения времени игры
            saves = self.save_system.get_all_saves()
            save = next((s for s in saves if s.save_id == save_id), None)
            
            if save:
                self.loaded_save_id = save_id
                self.game_name = save.name
                self.play_time = save.play_time
                
                # Здесь бы мы использовали game_data для восстановления состояния игры
                # Например:
                # self.player.position = game_data.get("player_position", [0, 0])
                # self.score = game_data.get("score", 0)
                # self.level = game_data.get("level", 1)
                
                print(f"Игра загружена: {save.name} (Время игры: {save.format_play_time()})")
                return True
                
        except Exception as e:
            print(f"Ошибка загрузки игры: {e}")
            
        return False
        
    def handle_input(self):
        """
        Обрабатывает пользовательский ввод для игровой сцены.
        """
        if pyray.is_mouse_button_pressed(pyray.MOUSE_BUTTON_LEFT):
            mouse_pos = pyray.get_mouse_position()
            for button in self.buttons:
                button.handle_click((mouse_pos.x, mouse_pos.y))
    
    def update(self, delta_time: float):
        """
        Обновляет игровую логику, включая анимацию кнопок и эффекты частиц.
        """
        # Здесь бы происходила обновление игровой логики
        
        # Обновляем анимации кнопок
        for button in self.buttons:
            button.update(delta_time)
            
        # Обновляем систему частиц
        particle_system.update(delta_time)
        
        # Изредка создаем частицы на экране для декоративного эффекта
        if random.random() < 0.03:  # 3% шанс за кадр
            screen_width, screen_height = self.scene_manager.get_screen_dimensions()
            # Создаем случайную позицию на экране
            rand_x = random.uniform(50, screen_width - 50)
            rand_y = random.uniform(50, screen_height - 50)
            
            # Создаем мягко мерцающие частицы
            particle_system.create_particles_burst(
                rand_x, rand_y,
                (255, 255, 255, 100),  # Прозрачный белый
                count=1,
                speed_min=2.0,
                speed_max=10.0,
                lifetime_min=0.8,
                lifetime_max=2.0,
                size_min=1.0,
                size_max=3.0
            )
        
    def draw(self):
        """
        Отрисовывает игровую сцену и эффекты частиц.
        """
        # Очищаем фон черным цветом
        pyray.clear_background((0, 0, 0, 255))  # ЧЕРНЫЙ
        
        # Отрисовываем частицы в фоне
        particle_system.draw()
        
        # Отрисовываем элементы игры (временный текст)
        pyray.draw_text(
            "Game In Development",
            250,
            250,
            30,
            (255, 255, 255, 255)  # БЕЛЫЙ
        )
        
        # Отображаем информацию об игре
        session_time = (datetime.datetime.now() - self.start_time).total_seconds()
        total_seconds = int(self.play_time + session_time)
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        
        play_time_text = f"Play time: {minutes}m {seconds}s"
        pyray.draw_text(
            play_time_text,
            250,
            300,
            20,
            (200, 200, 200, 255)  # СВЕТЛО-СЕРЫЙ
        )
        
        # Отрисовываем все кнопки
        for button in self.buttons:
            button.draw()
