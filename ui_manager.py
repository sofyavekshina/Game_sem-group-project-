import pyray as pr
from enum import Enum
from baselogic.math import Vector2
from ui.main_menu import MainMenu
from ui.continue_menu import ContinueMenu
from ui.settings_menu import SettingsMenu
from ui.sound_manager import SoundManager
from ui.transitions import FadeTransition
from baselogic.scene import GameObjectList

class MenuState(Enum):
    """
    Перечисление состояний меню.
    """
    MAIN_MENU = 0
    CONTINUE_MENU = 1
    SETTINGS = 2
    GAME = 3

class UIManager:
    """
    Менеджер пользовательского интерфейса, управляющий переключением между различными экранами UI.
    """
    
    def __init__(self, screen_width: int, screen_height: int):
        """
        Инициализирует менеджер UI.
        
        Args:
            screen_width (int): Ширина экрана.
            screen_height (int): Высота экрана.
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.current_state = MenuState.MAIN_MENU
        self.previous_state = None
        
        # Создаем менеджер звуков с безопасной инициализацией
        try:
            self.sound_manager = SoundManager("sound_settings.json")
        except Exception as e:
            print(f"Ошибка при создании SoundManager: {e}")
            self.sound_manager = None
        
        # Создаем эффект перехода между меню
        self.transition = FadeTransition(0.5)
        self.transitioning = False
        self.next_ui = None
        
        # Создаем списки для хранения UI объектов
        self.ui_objects = GameObjectList()
        
        # Инициализируем все экраны UI
        self.main_menu = MainMenu(
            screen_width, screen_height,
            self.start_game, self.show_continue_menu, self.show_settings
        )
        
        self.continue_menu = ContinueMenu(
            screen_width, screen_height,
            self.show_main_menu, self.load_game
        )
        
        self.settings_menu = SettingsMenu(
            screen_width, screen_height,
            self.sound_manager, self.show_main_menu
        )
        
        # Текущий активный UI
        self.active_ui = self.main_menu
        
        # Пытаемся загрузить звуки (в реальной игре)
        # self._load_sound_assets()
    
    def _load_sound_assets(self):
        """
        Загружает звуковые ресурсы.
        """
        # Это заглушка, в реальной игре здесь была бы загрузка звуков
        try:
            # Звуки интерфейса
            self.sound_manager.load_sound("ui_hover", "assets/sounds/ui_hover.wav")
            self.sound_manager.load_sound("ui_click", "assets/sounds/ui_click.wav")
            
            # Фоновая музыка для меню
            self.sound_manager.load_music("menu_music", "assets/music/menu_theme.mp3")
            self.sound_manager.play_music("menu_music")
        except Exception as e:
            print(f"Ошибка при загрузке звуков: {e}")
    
    def _transition_to(self, menu_state, ui):
        """
        Запускает анимацию перехода к новому UI.
        
        Args:
            menu_state (MenuState): Новое состояние меню.
            ui: Новый UI.
        """
        self.previous_state = self.current_state
        self.transitioning = True
        self.next_ui = ui
        self.next_state = menu_state
        self.transition.start(True)
    
    def _complete_transition(self):
        """
        Завершает переход к новому UI.
        """
        self.current_state = self.next_state
        self.active_ui = self.next_ui
        self.transitioning = False
        self.next_ui = None
    
    def start_game(self):
        """
        Запускает новую игру.
        """
        print("Запуск новой игры...")
        # Воспроизводим звук нажатия (в реальной игре)
        # self.sound_manager.play_sound("ui_click")
        
        # В реальной игре здесь был бы код для запуска новой игры
        # self._transition_to(MenuState.GAME, game_ui)
    
    def show_continue_menu(self):
        """
        Показывает меню продолжения игры.
        """
        # Воспроизводим звук нажатия (в реальной игре)
        # self.sound_manager.play_sound("ui_click")
        
        # Запускаем переход к меню продолжения
        self._transition_to(MenuState.CONTINUE_MENU, self.continue_menu)
    
    def show_settings(self):
        """
        Показывает меню настроек.
        """
        # Воспроизводим звук нажатия (в реальной игре)
        # self.sound_manager.play_sound("ui_click")
        
        # Запускаем переход к меню настроек
        self._transition_to(MenuState.SETTINGS, self.settings_menu)
    
    def show_main_menu(self):
        """
        Показывает главное меню.
        """
        # Воспроизводим звук нажатия (в реальной игре)
        # self.sound_manager.play_sound("ui_click")
        
        # Запускаем переход к главному меню
        self._transition_to(MenuState.MAIN_MENU, self.main_menu)
    
    def load_game(self, save_info):
        """
        Загружает сохраненную игру.
        
        Args:
            save_info (dict): Информация о выбранной сохраненной игре.
        """
        print(f"Загрузка игры: {save_info['name']}...")
        # Воспроизводим звук нажатия (в реальной игре)
        # self.sound_manager.play_sound("ui_click")
        
        # В реальной игре здесь был бы код для загрузки сохраненной игры
        # self._transition_to(MenuState.GAME, game_ui)
    
    def process_input(self):
        """
        Обрабатывает пользовательский ввод с расширенной отладочной информацией.
        """
        try:
            # Получаем текущую позицию мыши
            mouse_x = pr.get_mouse_x()
            mouse_y = pr.get_mouse_y()
            mouse_pos = Vector2(mouse_x, mouse_y)
            

            
            # Обновляем активный UI с текущей позицией мыши только если не в переходе
            if not self.transitioning:
                try:
                    if self.active_ui is not None and hasattr(self.active_ui, 'update') and callable(self.active_ui.update):
                        self.active_ui.update(mouse_pos)
                    
                    # Обрабатываем клик мыши
                    if pr.is_mouse_button_pressed(pr.MOUSE_LEFT_BUTTON):
                        if self.active_ui is not None and hasattr(self.active_ui, 'on_click') and callable(self.active_ui.on_click):
                            result = self.active_ui.on_click(mouse_pos)
                except Exception as e:
                    print(f"Ошибка при обработке ввода в активном UI: {e}")
        except Exception as e:
            print(f"Критическая ошибка при обработке ввода: {e}")
    
    def update(self):
        """
        Обновляет состояние UI.
        """
        # Обновляем звуки (в реальной игре)
        # self.sound_manager.update_music()
        
        # Обновляем анимацию перехода
        delta_time = pr.get_frame_time()
        if self.transitioning:
            self.transition.update(delta_time)
            
            # Если переход завершен
            if self.transition.complete:
                self._complete_transition()
        
        # Обрабатываем пользовательский ввод
        self.process_input()
    
    def draw(self):
        """
        Отрисовывает текущий активный UI.
        """
        try:
            # Рисуем активный UI если он существует
            if self.active_ui is not None and hasattr(self.active_ui, 'draw') and callable(self.active_ui.draw):
                self.active_ui.draw()
            else:
                # Если нет активного UI, просто рисуем черный фон
                pr.clear_background(pr.BLACK)
                
            # Если в процессе перехода, рисуем эффект перехода
            if self.transitioning and hasattr(self.transition, 'draw'):
                self.transition.draw(self.screen_width, self.screen_height)
        except Exception as e:
            # В случае ошибки отрисовки, показываем черный фон и сообщение об ошибке
            pr.clear_background(pr.BLACK)
            pr.draw_text(
                f"Ошибка отрисовки: {e}", 
                10, 10, 20, pr.WHITE
            )
