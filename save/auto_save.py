'''Автосохранения'''
import os
import time
import threading
import datetime
from save.save import SaveManager
from baselogic.fps import FPSmanager
from baselogic.scene import Scene


class AutoSaveManager:
    '''Менеджер автосохранений'''
    
    def __init__(self, save_dir="saves/auto", interval=300):
        """
        Инициализирует менеджер автосохранений.
        
        Args:
            save_dir (str): Директория для автосохранений.
            interval (int): Интервал между автосохранениями в секундах (по умолчанию 5 минут).
        """
        self.save_dir = save_dir
        self.interval = interval
        self.autosave_timer = None
        self.is_active = False
        self.game_time = 0
        self.game_start_time = None
        self.last_save_time = 0
        
        # Создаем директорию, если её не существует
        if not os.path.exists(save_dir):
            os.makedirs(save_dir)
            
    def start(self, current_scene=None, player_name="Игрок", game_data=None):
        """
        Запускает таймер автосохранений.
        
        Args:
            current_scene (Scene): Текущая сцена игры.
            player_name (str): Имя игрока.
            game_data (dict): Дополнительные данные игры.
        """
        self.is_active = True
        self.game_time = 0
        self.game_start_time = time.time()
        self.current_scene = current_scene
        self.player_name = player_name
        self.game_data = game_data or {}
        
        # Создаем первое автосохранение при запуске
        self._create_autosave()
        
        # Запускаем таймер для последующих автосохранений
        self._schedule_next_autosave()
    
    def stop(self):
        """
        Останавливает таймер автосохранений и создает финальное сохранение.
        
        Returns:
            str: Путь к файлу последнего сохранения или None, если сохранение не удалось.
        """
        if not self.is_active:
            return None
            
        self.is_active = False
        
        # Отменяем таймер, если он запущен
        if self.autosave_timer:
            self.autosave_timer.cancel()
            self.autosave_timer = None
        
        # Создаем финальное сохранение
        return self._create_autosave("final")
    
    def pause(self):
        """
        Приостанавливает автосохранения, но сохраняет текущее состояние.
        """
        if not self.is_active:
            return
            
        # Обновляем счетчик времени игры
        self._update_game_time()
        
        # Отменяем таймер, если он запущен
        if self.autosave_timer:
            self.autosave_timer.cancel()
            self.autosave_timer = None
            
        # Создаем сохранение при постановке на паузу
        self._create_autosave("pause")
    
    def resume(self):
        """
        Возобновляет автосохранения после паузы.
        """
        if not self.is_active:
            return
            
        # Обновляем время начала игры с учетом паузы
        self.game_start_time = time.time() - self.game_time
        
        # Запускаем таймер снова
        self._schedule_next_autosave()
    
    def update_scene(self, scene):
        """
        Обновляет текущую сцену для будущих автосохранений.
        
        Args:
            scene (Scene): Новая сцена игры.
        """
        self.current_scene = scene
        
    def _extract_timer_data(self):
        """
        Извлекает данные о таймере из текущей сцены.
        
        Returns:
            dict: Данные о таймере, если он найден, иначе пустой словарь.
        """
        if not self.current_scene:
            return {}
            
        # Ищем таймер в uiobjects сцены
        timer = None
        for obj in self.current_scene.uiobjects:
            if obj.name == "timer" and hasattr(obj, 'time'):
                timer = obj
                break
                
        if not timer:
            return {}
            
        # Извлекаем данные о таймере
        timer_data = {
            'timer_time': timer.time,
            'timer_position': {
                'x': timer.position.x,
                'y': timer.position.y
            },
            'timer_text_position': {
                'x': timer.text.position.x if hasattr(timer, 'text') else 10,
                'y': timer.text.position.y if hasattr(timer, 'text') else 15
            },
            'timer_format': timer.text_format if hasattr(timer, 'text_format') else "Time left: {minutes}:{seconds}",
            'timer_exact_time': timer.time  # Дублируем значение для гарантии
        }
        
        return timer_data
        
    def _extract_coins_data(self):
        """
        Извлекает данные о монетах из текущей сцены.
        
        Returns:
            dict: Данные о монетах, если счетчик монет найден, иначе пустой словарь.
        """
        if not self.current_scene:
            return {}
            
        # Ищем счетчик монет в uiobjects сцены
        coin_counter = None
        for obj in self.current_scene.uiobjects:
            if (obj.name == "coin counter" and hasattr(obj, 'coins')) or \
               (hasattr(obj, 'tags') and "coin-counter" in obj.tags and hasattr(obj, 'coins')):
                coin_counter = obj
                break
                
        if not coin_counter:
            return {}
            
        # Извлекаем данные о монетах
        coins_data = {
            'coins_amount': coin_counter.coins,
            'coins_per_time_fix': coin_counter.coins_ptf if hasattr(coin_counter, 'coins_ptf') else 15,
            'coins_per_time_mult': coin_counter.coins_ptm if hasattr(coin_counter, 'coins_ptm') else 5,
            'coins_time': coin_counter.time if hasattr(coin_counter, 'time') else 60 * FPSmanager().get_fps(),
            'coins_position': {
                'x': coin_counter.position.x,
                'y': coin_counter.position.y
            }
        }
        
        return coins_data
    
    def update_game_data(self, game_data):
        """
        Обновляет данные игры для будущих автосохранений.
        
        Args:
            game_data (dict): Новые данные игры.
        """
        self.game_data.update(game_data)
    
    def get_latest_save(self):
        """
        Возвращает путь к последнему автосохранению.
        
        Returns:
            str: Путь к файлу последнего автосохранения или None, если автосохранений нет.
        """
        saves = SaveManager.get_save_files(self.save_dir)
        if not saves:
            return None
            
        # Находим самое новое сохранение по времени модификации файла
        latest_save = max(saves, key=os.path.getmtime)
        return latest_save
    
    def load_latest_save(self):
        """
        Загружает последнее автосохранение.
        
        Returns:
            tuple: (сцена, метаданные) или (None, None), если автосохранений нет.
        """
        latest_save = self.get_latest_save()
        if not latest_save:
            return None, None
            
        save_manager = SaveManager(latest_save)
        return save_manager.load_scene()
    
    def _update_game_time(self):
        """
        Обновляет счетчик времени игры.
        """
        if self.game_start_time:
            self.game_time = time.time() - self.game_start_time
    
    def _create_autosave(self, save_type="auto"):
        """
        Создает автосохранение.
        
        Args:
            save_type (str): Тип сохранения ('auto', 'pause', 'final').
            
        Returns:
            str: Путь к файлу сохранения или None, если сохранение не удалось.
        """
        if not self.current_scene:
            return None
            
        # Обновляем счетчик времени игры
        self._update_game_time()
        
        # Форматируем имя файла с датой и временем
        now = datetime.datetime.now()
        date_str = now.strftime("%Y%m%d_%H%M%S")
        save_file = os.path.join(self.save_dir, f"{save_type}_{date_str}.sav")
        
        # Извлекаем данные таймера из сцены
        timer_data = self._extract_timer_data()
        
        # Извлекаем данные о монетах из сцены
        coins_data = self._extract_coins_data()
        
        # Создаем метаданные
        metadata = {
            'player_name': self.player_name,
            'game_time': self.game_time,
            'save_type': save_type,
            'name': f"Автосохранение ({now.strftime('%d.%m.%Y %H:%M')})"
        }
        
        # Добавляем данные таймера в метаданные
        if timer_data:
            metadata.update(timer_data)
            
        # Добавляем данные о монетах в метаданные
        if coins_data:
            metadata.update(coins_data)
        
        # Добавляем дополнительные данные игры
        if self.game_data:
            metadata.update(self.game_data)
        
        # Сохраняем сцену с метаданными
        save_manager = SaveManager(save_file)
        success = save_manager.save_scene(self.current_scene, metadata)
        
        if success:
            self.last_save_time = time.time()
            # Создаем также версию только с метаданными для совместимости с JSON-загрузкой
            json_save_file = os.path.join(self.save_dir, f"{save_type}_{date_str}.json")
            try:
                with open(json_save_file, 'w') as f:
                    import json
                    json.dump(metadata, f, indent=4)
            except Exception as e:
                print(f"Ошибка при создании JSON-версии сохранения: {e}")
            
            return save_file
            
        return None
    
    def _schedule_next_autosave(self):
        """
        Планирует следующее автосохранение.
        """
        if not self.is_active:
            return
            
        # Отменяем предыдущий таймер, если он есть
        if self.autosave_timer:
            self.autosave_timer.cancel()
        
        # Создаем новый таймер
        self.autosave_timer = threading.Timer(self.interval, self._autosave_callback)
        self.autosave_timer.daemon = True  # Делаем поток демоном, чтобы он не блокировал завершение программы
        self.autosave_timer.start()
    
    def _autosave_callback(self):
        """
        Функция обратного вызова для автосохранения.
        """
        self._create_autosave()
        self._schedule_next_autosave()  # Планируем следующее автосохранение