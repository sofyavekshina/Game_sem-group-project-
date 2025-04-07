"""
Система сохранений для игры StarMSHP.
Этот модуль включает функциональность для сохранения и загрузки игровых данных.
"""
import os
import json
import datetime
from typing import List, Dict, Any, Optional

class SavedGame:
    """
    Представляет сохраненную игру с метаданными.
    """
    def __init__(self, name: str, save_id: str, created_at: datetime.datetime, play_time: float):
        """
        Инициализирует сохраненную игру.
        
        :param name: Название сохраненной игры
        :param save_id: Уникальный идентификатор сохранения
        :param created_at: Когда было создано сохранение
        :param play_time: Как долго игра была в игре (в секундах)
        """
        self.name = name
        self.save_id = save_id
        self.created_at = created_at
        self.play_time = play_time
        
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'SavedGame':
        """
        Создает объект SavedGame из словаря.
        
        :param data: Словарь, содержащий данные сохраненной игры
        :return: Объект SavedGame
        """
        created_at = datetime.datetime.fromisoformat(data.get('created_at', datetime.datetime.now().isoformat()))
        return cls(
            name=data.get('name', 'Unnamed Game'),
            save_id=data.get('save_id', ''),
            created_at=created_at,
            play_time=data.get('play_time', 0.0)
        )
        
    def to_dict(self) -> Dict[str, Any]:
        """
        Преобразует объект SavedGame в словарь для сериализации.
        
        :return: Словарное представление сохраненной игры
        """
        return {
            'name': self.name,
            'save_id': self.save_id,
            'created_at': self.created_at.isoformat(),
            'play_time': self.play_time
        }
        
    def format_play_time(self) -> str:
        """
        Форматирует время игры в удобочитаемый формат.
        
        :return: Отформатированная строка времени игры (например, "2h 15m")
        """
        hours = int(self.play_time // 3600)
        minutes = int((self.play_time % 3600) // 60)
        
        if hours > 0:
            return f"{hours}h {minutes:02d}m"
        else:
            return f"{minutes}m"
        
    def format_date(self) -> str:
        """
        Форматирует дату создания в удобочитаемый формат.
        
        :return: Отформатированная строка даты (например, "Apr 2, 2025")
        """
        return self.created_at.strftime("%b %d, %Y")


class SaveSystem:
    """
    Обрабатывает сохранение и загрузку игровых данных.
    """
    SAVE_DIR = "saves"
    SAVE_METADATA_FILE = "save_metadata.json"
    
    def __init__(self):
        """
        Инициализирует систему сохранений и обеспечивает существование директории сохранений.
        """
        os.makedirs(self.SAVE_DIR, exist_ok=True)
        
    def get_save_metadata_path(self) -> str:
        """
        Получает путь к файлу метаданных сохранений.
        
        :return: Полный путь к файлу метаданных сохранений
        """
        return os.path.join(self.SAVE_DIR, self.SAVE_METADATA_FILE)
        
    def save_game(self, name: str, game_data: Dict[str, Any], play_time: float) -> SavedGame:
        """
        Сохраняет игру на диск.
        
        :param name: Название сохранения
        :param game_data: Данные состояния игры для сохранения
        :param play_time: Время игры в секундах
        :return: Объект SavedGame, представляющий сохраненную игру
        """
        save_id = f"save_{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}"
        created_at = datetime.datetime.now()
        
        saved_game = SavedGame(name, save_id, created_at, play_time)
        
        game_data_path = os.path.join(self.SAVE_DIR, f"{save_id}.json")
        with open(game_data_path, 'w') as f:
            json.dump(game_data, f)
            
        self._update_save_metadata(saved_game)
        
        return saved_game
        
    def load_game(self, save_id: str) -> Dict[str, Any]:
        """
        Загружает игровые данные из файла сохранения.
        
        :param save_id: ID сохранения для загрузки
        :return: Данные состояния игры
        """
        game_data_path = os.path.join(self.SAVE_DIR, f"{save_id}.json")
        
        if not os.path.exists(game_data_path):
            raise FileNotFoundError(f"Save file {save_id} not found")
            
        with open(game_data_path, 'r') as f:
            return json.load(f)
            
    def get_all_saves(self) -> List[SavedGame]:
        """
        Получает список всех сохраненных игр.
        
        :return: Список объектов SavedGame
        """
        metadata_path = self.get_save_metadata_path()
        
        if not os.path.exists(metadata_path):
            return []
            
        with open(metadata_path, 'r') as f:
            try:
                saves_data = json.load(f)
                return [SavedGame.from_dict(save_data) for save_data in saves_data]
            except json.JSONDecodeError:
                return []
                
    def delete_save(self, save_id: str) -> bool:
        """
        Удаляет сохраненную игру.
        
        :param save_id: ID сохранения для удаления
        :return: True если успешно, False в противном случае
        """
        game_data_path = os.path.join(self.SAVE_DIR, f"{save_id}.json")
        
        if not os.path.exists(game_data_path):
            return False
            
        os.remove(game_data_path)
        
        saves = self.get_all_saves()
        updated_saves = [save for save in saves if save.save_id != save_id]
        
        self._write_save_metadata(updated_saves)
        
        return True
        
    def _update_save_metadata(self, saved_game: SavedGame) -> None:
        """
        Обновляет файл метаданных сохранений новым сохранением.
        
        :param saved_game: Объект SavedGame для добавления/обновления
        """
        saves = self.get_all_saves()
        
        saves = [save for save in saves if save.save_id != saved_game.save_id]
        
        saves.append(saved_game)
        
        self._write_save_metadata(saves)
        
    def _write_save_metadata(self, saves: List[SavedGame]) -> None:
        """
        Записывает метаданные сохранений на диск.
        
        :param saves: Список объектов SavedGame для записи
        """
        metadata_path = self.get_save_metadata_path()
        
        saves_data = [save.to_dict() for save in saves]
        
        with open(metadata_path, 'w') as f:
            json.dump(saves_data, f)