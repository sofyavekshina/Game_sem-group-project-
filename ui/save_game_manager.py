"""
Модуль для управления сохранениями игры.
"""
import json
import os
import datetime

class SaveGameManager:
    """
    Менеджер сохранений игры.
    """
    def __init__(self, saves_dir: str = "saves"):
        """
        Инициализирует менеджер сохранений.
        
        Args:
            saves_dir (str): Директория для сохранений.
        """
        self.saves_dir = saves_dir
        
        # Создаем директорию для сохранений, если она не существует
        if not os.path.exists(saves_dir):
            os.makedirs(saves_dir)
    
    def get_all_saves(self):
        """
        Получает список всех сохранений.
        
        Returns:
            list: Список информации о сохранениях.
        """
        saves = []
        
        # Проверяем, существует ли директория
        if not os.path.exists(self.saves_dir):
            return saves
        
        # Получаем список файлов сохранений
        save_files = [f for f in os.listdir(self.saves_dir) if f.endswith(".json")]
        
        # Загружаем информацию из каждого файла
        for save_file in save_files:
            try:
                save_path = os.path.join(self.saves_dir, save_file)
                with open(save_path, "r") as file:
                    save_data = json.load(file)
                    
                # Добавляем полный путь к файлу
                save_data["file_path"] = save_path
                
                saves.append(save_data)
            except Exception as e:
                print(f"Ошибка при загрузке сохранения {save_file}: {e}")
        
        # Сортируем сохранения по дате (новые сверху)
        saves.sort(key=lambda x: x.get("timestamp", 0), reverse=True)
        
        return saves
    
    def load_save(self, save_id):
        """
        Загружает сохранение по его идентификатору.
        
        Args:
            save_id (str): Идентификатор сохранения.
            
        Returns:
            dict: Данные сохранения или None, если сохранение не найдено.
        """
        save_path = os.path.join(self.saves_dir, f"{save_id}.json")
        
        if not os.path.exists(save_path):
            return None
            
        try:
            with open(save_path, "r") as file:
                save_data = json.load(file)
            return save_data
        except Exception as e:
            print(f"Ошибка при загрузке сохранения {save_id}: {e}")
            return None
    
    def save_game(self, save_id, game_data, name=None):
        """
        Сохраняет игру.
        
        Args:
            save_id (str): Идентификатор сохранения.
            game_data (dict): Данные игры для сохранения.
            name (str, optional): Имя сохранения. Если не указано, будет использована текущая дата и время.
            
        Returns:
            bool: True если сохранение успешно, False в противном случае.
        """
        # Если директория не существует, создаем ее
        if not os.path.exists(self.saves_dir):
            os.makedirs(self.saves_dir)
            
        # Добавляем метаданные к сохранению
        now = datetime.datetime.now()
        timestamp = now.timestamp()
        date_str = now.strftime("%d.%m.%Y %H:%M")
        
        game_data["id"] = save_id
        game_data["timestamp"] = timestamp
        game_data["date"] = date_str
        game_data["name"] = name or f"Сохранение от {date_str}"
        
        # Сохраняем данные в файл
        save_path = os.path.join(self.saves_dir, f"{save_id}.json")
        
        try:
            with open(save_path, "w") as file:
                json.dump(game_data, file, indent=4)
            return True
        except Exception as e:
            print(f"Ошибка при сохранении игры {save_id}: {e}")
            return False
    
    def delete_save(self, save_id):
        """
        Удаляет сохранение.
        
        Args:
            save_id (str): Идентификатор сохранения.
            
        Returns:
            bool: True если удаление успешно, False в противном случае.
        """
        save_path = os.path.join(self.saves_dir, f"{save_id}.json")
        
        if not os.path.exists(save_path):
            return False
            
        try:
            os.remove(save_path)
            return True
        except Exception as e:
            print(f"Ошибка при удалении сохранения {save_id}: {e}")
            return False
    
    def create_test_saves(self, count: int = 3):
        """
        Создает тестовые сохранения для демонстрации.
        
        Args:
            count (int): Количество тестовых сохранений.
            
        Returns:
            list: Список созданных сохранений.
        """
        created_saves = []
        
        for i in range(1, count + 1):
            # Генерируем тестовые данные
            save_id = f"test_save_{i}"
            name = f"Тестовое сохранение {i}"
            
            # Создаем тестовые данные игры
            game_data = {
                "player": {
                    "name": f"Игрок {i}",
                    "level": i * 5,
                    "health": 100,
                    "score": i * 1000
                },
                "game_time": i * 3600,  # время игры в секундах
                "location": f"Уровень {i}"
            }
            
            # Создаем временную отметку в прошлом
            now = datetime.datetime.now()
            past_time = now - datetime.timedelta(days=i, hours=i)
            game_data["timestamp"] = past_time.timestamp()
            
            # Сохраняем
            self.save_game(save_id, game_data, name)
            created_saves.append(game_data)
        
        return created_saves
    
    def format_game_time(self, seconds):
        """
        Форматирует время игры в человекочитаемый формат.
        
        Args:
            seconds (int): Время в секундах.
            
        Returns:
            str: Отформатированное время.
        """
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        
        if hours > 0:
            return f"{hours} ч {minutes} мин"
        else:
            return f"{minutes} мин"