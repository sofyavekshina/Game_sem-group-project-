import pyray as pr
import os
import uuid
import json
from enum import Enum
from baselogic.math import Vector2
from ui.main_menu import MainMenu
from ui.continue_menu import ContinueMenu
from ui.settings_menu import SettingsMenu
from ui.new_game_menu import NewGameMenu
from ui.sound_manager import SoundManager
from ui.transitions import FadeTransition
from ui.game_starter import GameStarter
from ui.pause_menu import PauseMenu
from ui.game_over_menu import GameOverMenu
from baselogic.scene import GameObjectList
from save.auto_save import AutoSaveManager

class MenuState(Enum):
    """
    Перечисление состояний меню.
    """
    MAIN_MENU = 0
    CONTINUE_MENU = 1
    SETTINGS = 2
    NEW_GAME = 3
    GAME = 4
    PAUSE = 5
    GAME_OVER = 6  # Состояние окончания игры Добавляем состояние паузы

class UIManager:
    """
    Менеджер пользовательского интерфейса, управляющий переключением между различными экранами UI.
    """
    
    # Singleton instance
    _instance = None
    
    @classmethod
    def get_instance(cls):
        """Возвращает единственный экземпляр UIManager"""
        return cls._instance
    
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
        
        # Инициализируем менеджер автосохранений (интервал 5 минут)
        self.auto_save_manager = AutoSaveManager(save_dir="saves/auto", interval=300)
        
        # Генерируем уникальный идентификатор сессии
        self.session_id = str(uuid.uuid4())
        
        # Директория для сохранений пользователя
        self.user_saves_dir = "saves/user"
        if not os.path.exists(self.user_saves_dir):
            os.makedirs(self.user_saves_dir)
        
        # Инициализируем все экраны UI
        self.main_menu = MainMenu(
            screen_width, screen_height,
            self.show_new_game_menu, self.show_continue_menu, self.show_settings
        )
        
        self.continue_menu = ContinueMenu(
            screen_width, screen_height,
            self.show_main_menu, self.load_game
        )
        
        self.settings_menu = SettingsMenu(
            screen_width, screen_height,
            self.sound_manager, self.show_main_menu
        )
        
        self.new_game_menu = NewGameMenu(
            screen_width, screen_height,
            self.show_main_menu, self.start_game_with_save
        )
        
        # Инициализируем запускатель игры
        self.game_starter = GameStarter(screen_width, screen_height)
        
        # Инициализируем меню паузы с дополнительной опцией сохранения
        self.pause_menu = PauseMenu(
            screen_width, screen_height,
            self.resume_game, self.show_main_menu, self.save_game_manual
        )
        
        # Инициализируем меню окончания игры (будет создано при необходимости)
        self.game_over_menu = None
        
        # Текущий активный UI
        self.active_ui = self.main_menu
        
        # Флаг для паузы
        self.is_paused = False
        
        # Устанавливаем singleton instance
        UIManager._instance = self
        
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
    
    def show_new_game_menu(self):
        """
        Показывает меню создания новой игры.
        """
        print("Открытие меню новой игры...")
        # Воспроизводим звук нажатия (в реальной игре)
        # self.sound_manager.play_sound("ui_click")
        
        # Запускаем переход к меню новой игры
        self._transition_to(MenuState.NEW_GAME, self.new_game_menu)
    
    def start_game_with_save(self, save_data):
        """
        Запускает новую игру с данными сохранения.
        
        Args:
            save_data (dict): Данные сохранения.
        """
        print(f"Запуск новой игры с сохранением: {save_data.get('player_name', 'Без имени')}")
        # Воспроизводим звук нажатия (в реальной игре)
        # self.sound_manager.play_sound("ui_click")
        
        # Запускаем игру через game_starter
        self.game_starter.start_game(save_data)
        self._transition_to(MenuState.GAME, None)  # None, так как игровой UI будет запущен в demomain.py
        
        # Запускаем автосохранения после инициализации игры
        player_name = save_data.get('player_name', 'Игрок')
        self._start_auto_save(player_name, save_data)
    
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
        # Если игра была активна, сохраняем ее состояние при выходе в меню
        if self.current_state == MenuState.GAME:
            self._save_game_on_exit()
        
        # Останавливаем автосохранения, если они были активны
        if hasattr(self, 'auto_save_manager') and self.auto_save_manager.is_active:
            self.auto_save_manager.stop()
        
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
        
        # Извлекаем путь к файлу сохранения
        file_path = save_info.get('file_path')
        if not file_path or not os.path.exists(file_path):
            print(f"Ошибка: файл сохранения не существует: {file_path}")
            return
        
        try:
            # Обрабатываем два возможных формата: бинарный (.sav) и JSON
            if file_path.endswith('.json'):
                # Для JSON файлов используем прямую загрузку через SaveGameManager
                # Поскольку они не содержат сцену, а только метаданные
                with open(file_path, 'r') as f:
                    metadata = json.load(f)
                
                # Создаем новую игру с метаданными
                combined_data = save_info.copy()
                combined_data.update(metadata)
                
                # Запускаем новую игру с данными из сохранения
                self.start_game_with_save(combined_data)
                
            else:
                # Для бинарных .sav файлов используем SaveManager
                from save.save import SaveManager
                save_manager = SaveManager(file_path)
                loaded_scene, metadata = save_manager.load_scene()
                
                if not loaded_scene:
                    print(f"Ошибка: не удалось загрузить сцену из {file_path}")
                    return
                    
                # Объединяем метаданные и оригинальную информацию о сохранении
                combined_data = save_info.copy()
                if metadata:
                    combined_data.update(metadata)
                    
                # Запускаем игру с загруженными данными
                self.start_game_with_loaded_save(combined_data, loaded_scene)
            
        except Exception as e:
            print(f"Ошибка при загрузке сохранения: {e}")
            import traceback
            traceback.print_exc()
    
    def start_game_with_loaded_save(self, save_data, loaded_scene):
        """
        Запускает игру с уже загруженной сценой.
        
        Args:
            save_data (dict): Данные сохранения.
            loaded_scene (Scene): Загруженная сцена.
        """
        print(f"Запуск игры с загруженной сценой: {save_data.get('name', 'Без имени')}")
        
        # Перед запуском игры обновляем объекты в загруженной сцене
        self._update_game_objects_from_save_data(loaded_scene, save_data)
        
        # Запускаем игру через game_starter с указанием предзагруженной сцены
        # Используем только один переход (в UIManager), отключаем переход в GameStarter
        self.game_starter.start_game_with_loaded_scene(save_data, loaded_scene, skip_transition=True)
        self._transition_to(MenuState.GAME, None)
        
        # Запускаем автосохранения
        player_name = save_data.get('player_name', 'Игрок')
        self._start_auto_save(player_name, save_data, loaded_scene)
        
    def _update_game_objects_from_save_data(self, scene, save_data):
        """
        Обновляет объекты игры (таймер, счетчик монет и т.д.) в загруженной сцене 
        на основе данных из сохранения.
        
        Args:
            scene (Scene): Загруженная сцена.
            save_data (dict): Данные сохранения.
        """
        if not scene or not save_data:
            return
            
        # Обновляем таймер, если есть данные
        if 'timer_time' in save_data or 'timer_exact_time' in save_data:
            timer_value = None
            if 'timer_exact_time' in save_data:
                timer_value = int(save_data['timer_exact_time'])
            else:
                timer_value = int(save_data['timer_time'])
                
            # Находим таймер в сцене и обновляем его
            for obj in scene.uiobjects:
                if obj.name == "timer" and hasattr(obj, 'time'):
                    obj.time = timer_value
                    if hasattr(obj, 'text') and hasattr(obj, 'text_format'):
                        obj.text.text = obj.text_format.format(
                            minutes=f"{(obj.time // 60):02}", 
                            seconds=f"{(obj.time % 60):02}"
                        )
                    print(f"Обновлен таймер в загруженной сцене: {timer_value} секунд")
                    break
                    
        # Обновляем счетчик монет, если есть данные
        if 'coins_amount' in save_data:
            coins_amount = int(save_data['coins_amount'])
            for obj in scene.uiobjects:
                if (obj.name == "coin counter" and hasattr(obj, 'coins')) or \
                   (hasattr(obj, 'tags') and "coin-counter" in obj.tags and hasattr(obj, 'coins')):
                    obj.coins = coins_amount
                    print(f"Обновлен счетчик монет в загруженной сцене: {coins_amount} монет")
                    break
        
        # Запускаем игру через game_starter с указанием предзагруженной сцены
        # Используем только один переход (в UIManager), отключаем переход в GameStarter
        self.game_starter.start_game_with_loaded_scene(save_data, loaded_scene, skip_transition=True)
        self._transition_to(MenuState.GAME, None)
        
        # Запускаем автосохранения
        player_name = save_data.get('player_name', 'Игрок')
        self._start_auto_save(player_name, save_data, loaded_scene)
    
    def save_game_manual(self):
        """
        Сохраняет игру вручную по запросу пользователя.
        
        Returns:
            bool: True если сохранение успешно, False в противном случае.
        """
        if self.current_state != MenuState.GAME and self.current_state != MenuState.PAUSE:
            print("Ошибка: Нельзя сохранить игру, когда она не запущена")
            return False
            
        # Получаем текущую сцену и данные игры
        components = getattr(self.game_starter, 'game_components', {})
        if not components or 'current_scene' not in components:
            print("Ошибка: Нет активной сцены для сохранения")
            return False
            
        current_scene = components['current_scene']
        
        # Формируем имя файла сохранения с текущей датой
        import datetime
        date_str = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        save_name = f"Сохранение от {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}"
        file_name = f"manual_{date_str}.sav"
        save_path = os.path.join(self.user_saves_dir, file_name)
        
        # Получаем метаданные игры
        save_data = self.game_starter.save_data.copy() if hasattr(self.game_starter, 'save_data') else {}
        
        # Добавляем дополнительные метаданные
        save_data.update({
            'name': save_name,
            'save_type': 'manual',
            'game_time': self.auto_save_manager.game_time if self.auto_save_manager.is_active else 0
        })
        
        # Сохраняем игру
        try:
            from save.save import SaveManager
            save_manager = SaveManager(save_path)
            success = save_manager.save_scene(current_scene, save_data)
            
            if success:
                print(f"Игра успешно сохранена в {save_path}")
                # Обновляем список сохранений в меню, если оно открыто
                if hasattr(self, 'continue_menu'):
                    self.continue_menu.load_saved_games()
                return True
            else:
                print(f"Ошибка при сохранении игры в {save_path}")
                return False
                
        except Exception as e:
            print(f"Ошибка при сохранении игры: {e}")
            import traceback
            traceback.print_exc()
            return False
        
    def resume_game(self):
        """
        Возобновляет игру из состояния паузы.
        """
        print("Возобновление игры...")
        # Воспроизводим звук нажатия (в реальной игре)
        # if self.sound_manager:
        #     self.sound_manager.play_sound("ui_click")
        
        # Переключаемся обратно в состояние игры без анимации перехода
        self.current_state = MenuState.GAME
        self.is_paused = False
        
        # Возобновляем автосохранения
        if hasattr(self, 'auto_save_manager') and self.auto_save_manager.is_active:
            self.auto_save_manager.resume()
    
    def _start_auto_save(self, player_name, game_data, current_scene=None):
        """
        Запускает систему автосохранений.
        
        Args:
            player_name (str): Имя игрока.
            game_data (dict): Данные игры.
            current_scene (Scene, optional): Текущая сцена, если уже загружена.
        """
        # Если автосохранения уже активны, останавливаем их
        if hasattr(self, 'auto_save_manager') and self.auto_save_manager.is_active:
            self.auto_save_manager.stop()
            
        # Получаем текущую сцену, если она не передана
        if current_scene is None:
            components = getattr(self.game_starter, 'game_components', {})
            if components and 'current_scene' in components:
                current_scene = components['current_scene']
            else:
                print("Предупреждение: Нет активной сцены для автосохранений")
                return
                
        # Запускаем автосохранения
        self.auto_save_manager.start(current_scene, player_name, game_data)
        print(f"Автосохранения активированы для игрока {player_name}")
    
    def _save_game_on_exit(self):
        """
        Сохраняет игру при выходе в главное меню.
        
        Returns:
            str: Путь к файлу сохранения или None, если сохранение не удалось.
        """
        # Проверяем, запущены ли автосохранения
        if not hasattr(self, 'auto_save_manager') or not self.auto_save_manager.is_active:
            print("Автосохранения не активны, сохранение при выходе не выполнено")
            return None
            
        # Останавливаем автосохранения и создаем финальное сохранение
        final_save_path = self.auto_save_manager.stop()
        
        if final_save_path:
            print(f"Игра успешно сохранена при выходе в главное меню: {final_save_path}")
            
            # Обновляем список сохранений в меню, если оно открыто
            if hasattr(self, 'continue_menu'):
                self.continue_menu.load_saved_games()
                
            return final_save_path
        
        return None
        
    def toggle_pause(self):
        """
        Переключает состояние паузы.
        """
        if self.current_state == MenuState.GAME and not self.transitioning:
            # Если игра запущена и мы не в состоянии перехода
            if not self.is_paused:
                # Переходим в состояние паузы
                print("Постановка игры на паузу...")
                self.current_state = MenuState.PAUSE
                self.is_paused = True
                
                # Приостанавливаем автосохранения
                if hasattr(self, 'auto_save_manager') and self.auto_save_manager.is_active:
                    self.auto_save_manager.pause()
            else:
                # Возвращаемся из паузы
                self.resume_game()
        elif self.current_state == MenuState.PAUSE and not self.transitioning:
            # Если уже на паузе и нажали ESC снова - снимаем с паузы
            self.resume_game()
    
    def game_over(self, win: bool = False):
        """
        Обрабатывает окончание игры.
        
        Args:
            win (bool): True для победы, False для поражения.
        """
        print(f"Игра окончена. Результат: {'Победа' if win else 'Поражение'}")
        
        # Создаем меню окончания игры
        self.game_over_menu = GameOverMenu(
            self.screen_width, self.screen_height, 
            is_victory=win,
            back_to_menu_callback=self.show_main_menu,
            restart_game_callback=self.restart_current_game
        )
        
        # Переходим в состояние окончания игры
        self._transition_to(MenuState.GAME_OVER, self.game_over_menu)
    
    def restart_current_game(self):
        """
        Перезапускает текущую игру.
        """
        print("Перезапуск игры...")
        
        # Сбрасываем компоненты игры
        if hasattr(self.game_starter, 'game_components'):
            self.game_starter.game_components = None
        
        # Используем последние данные сохранения для перезапуска
        if hasattr(self.game_starter, 'save_data') and self.game_starter.save_data:
            self.start_game_with_save(self.game_starter.save_data)
        else:
            # Если нет данных сохранения, создаем новые по умолчанию
            default_save = {
                "player_name": "Игрок",
                "level": 1,
                "created_at": "сейчас"
            }
            self.start_game_with_save(default_save)
    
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
                    # Обновляем активный UI или специальные меню если они отображаются
                    if self.current_state == MenuState.PAUSE:
                        # В режиме паузы обновляем меню паузы
                        self.pause_menu.update(mouse_pos)
                    elif self.current_state == MenuState.GAME_OVER and self.game_over_menu:
                        # В режиме окончания игры обновляем меню окончания игры
                        self.game_over_menu.update(mouse_pos)
                    elif self.active_ui is not None and hasattr(self.active_ui, 'update') and callable(self.active_ui.update):
                        self.active_ui.update(mouse_pos)
                    
                    # Обрабатываем клик мыши (0 = левая кнопка мыши в PyRay)
                    if pr.is_mouse_button_pressed(0):
                        print(f"Обнаружен клик мыши в позиции: ({mouse_x}, {mouse_y})")
                        if self.current_state == MenuState.PAUSE:
                            # В режиме паузы отправляем клик в меню паузы
                            result = self.pause_menu.on_click(mouse_pos)
                            print(f"Результат обработки клика в меню паузы: {result}")
                        elif self.current_state == MenuState.GAME_OVER and self.game_over_menu:
                            # В режиме окончания игры отправляем клик в меню окончания игры
                            result = self.game_over_menu.on_click(mouse_pos)
                            print(f"Результат обработки клика в меню окончания игры: {result}")
                        elif self.active_ui is not None and hasattr(self.active_ui, 'on_click') and callable(self.active_ui.on_click):
                            result = self.active_ui.on_click(mouse_pos)
                            print(f"Результат обработки клика: {result}")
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
        
        # Получаем дельта-время для анимаций
        delta_time = pr.get_frame_time()
        
        # Проверяем, запускается ли игра или мы в паузе
        if self.current_state == MenuState.GAME or self.current_state == MenuState.PAUSE:
            # Проверяем, находимся ли мы в стадии перехода
            if self.transitioning:
                self.game_starter.update()
            else:
                # Если переход завершен, проверяем, запущена ли уже демо-сцена
                if not getattr(self.game_starter, 'game_components', None):
                    # Если сцена еще не запущена, запускаем ее
                    game_result = self.game_starter.launch_demo_scene()
                    
                    if game_result and isinstance(game_result, dict):
                        # Сохраняем ссылки на компоненты игры
                        self.game_starter.game_components = game_result
                        print("Игра успешно запущена в текущем окне!")
                    else:
                        print("Ошибка при запуске игры, возвращаемся в главное меню")
                        self.show_main_menu()
                else:
                    # Если сцена уже запущена и мы НЕ в режиме паузы, обновляем игру
                    components = getattr(self.game_starter, 'game_components', {})
                    
                    if self.current_state == MenuState.GAME and 'fps_manager' in components:
                        fps_manager = components['fps_manager']
                        if fps_manager.tick():
                            # Обновляем состояние игры
                            if 'mushrooms_manager' in components:
                                components['mushrooms_manager'].update()
                            
                            if 'current_scene' in components:
                                components['current_scene'].update()
                    
                    # Проверяем нажатие Esc для открытия/закрытия меню паузы
                    if pr.is_key_pressed(256):  # 256 = KEY_ESCAPE в pyray
                        print("Нажата клавиша Esc - переключение меню паузы")
                        self.toggle_pause()
        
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
            # Если в состоянии игры или паузы
            if self.current_state == MenuState.GAME or self.current_state == MenuState.PAUSE:
                # Рисуем черный фон
                pr.clear_background(pr.BLACK)
                
                # Если в процессе перехода, рисуем анимацию перехода
                if self.transitioning:
                    self.game_starter.draw()
                    
                    # Добавляем сообщение о запуске игры
                    pr.draw_text(
                        "Запуск игры...", 
                        self.screen_width // 2 - 100, 
                        self.screen_height // 2, 
                        30, (255, 255, 255, 255)
                    )
                else:
                    # Всегда рисуем игровую сцену, даже в режиме паузы
                    if self.game_starter and getattr(self.game_starter, 'game_components', None):
                        components = self.game_starter.game_components
                        # Рисуем текущую игровую сцену если компоненты существуют
                        if components and 'current_scene' in components:
                            components['current_scene'].draw()
                        
                        # Если в состоянии паузы, рисуем поверх меню паузы
                        if self.current_state == MenuState.PAUSE:
                            self.pause_menu.update(Vector2(pr.get_mouse_x(), pr.get_mouse_y()))  # Обновляем анимации паузы
                            self.pause_menu.draw()    # Рисуем меню паузы поверх игры
            
            # Если в состоянии окончания игры, рисуем меню окончания игры
            elif self.current_state == MenuState.GAME_OVER and self.game_over_menu:
                pr.clear_background(pr.BLACK)
                
                # Рисуем игровую сцену как фон (если есть)
                if self.game_starter and getattr(self.game_starter, 'game_components', None):
                    components = self.game_starter.game_components
                    if components and 'current_scene' in components:
                        components['current_scene'].draw()
                
                # Рисуем меню окончания игры поверх
                self.game_over_menu.draw()
            # Иначе рисуем активный UI меню
            elif self.active_ui is not None and hasattr(self.active_ui, 'draw') and callable(self.active_ui.draw):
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
