"""
Система настроек для игры StarMSHP.
Этот модуль обеспечивает функциональность для сохранения и загрузки игровых настроек.
"""
import os
import json
from typing import Dict, Any, Optional

class SettingsSystem:
    """
    Обрабатывает сохранение и загрузку настроек игры.
    """
    SETTINGS_DIR = "saves"
    SETTINGS_FILE = "game_settings.json"
    
    def __init__(self):
        """
        Инициализирует систему настроек и обеспечивает существование директории настроек.
        """
        os.makedirs(self.SETTINGS_DIR, exist_ok=True)
        self.default_settings = {
            "music_volume": 0.7,
            "sfx_volume": 0.8
        }
        
    def get_settings_path(self) -> str:
        """
        Получает путь к файлу настроек.
        
        :return: Полный путь к файлу настроек
        """
        return os.path.join(self.SETTINGS_DIR, self.SETTINGS_FILE)
        
    def save_settings(self, settings: Dict[str, Any]) -> None:
        """
        Сохраняет настройки игры в файл.
        
        :param settings: Словарь с настройками игры для сохранения
        """
        settings_path = self.get_settings_path()
        
        with open(settings_path, 'w') as f:
            json.dump(settings, f)
            
    def load_settings(self) -> Dict[str, Any]:
        """
        Загружает настройки игры из файла.
        Если файл не существует или поврежден, возвращает настройки по умолчанию.
        
        :return: Словарь с настройками игры
        """
        settings_path = self.get_settings_path()
        
        if not os.path.exists(settings_path):
            return self.default_settings.copy()
            
        try:
            with open(settings_path, 'r') as f:
                settings = json.load(f)
                # Проверяем, что все необходимые настройки присутствуют
                for key, default_value in self.default_settings.items():
                    if key not in settings:
                        settings[key] = default_value
                return settings
        except (json.JSONDecodeError, IOError):
            # В случае ошибки чтения файла, возвращаем настройки по умолчанию
            return self.default_settings.copy()
            
    def get_music_volume(self) -> float:
        """
        Получает громкость музыки из настроек.
        
        :return: Значение громкости музыки (от 0.0 до 1.0)
        """
        settings = self.load_settings()
        return settings.get("music_volume", self.default_settings["music_volume"])
        
    def set_music_volume(self, volume: float) -> None:
        """
        Устанавливает громкость музыки в настройках.
        
        :param volume: Новое значение громкости музыки (от 0.0 до 1.0)
        """
        settings = self.load_settings()
        settings["music_volume"] = volume
        self.save_settings(settings)
        
    def get_sfx_volume(self) -> float:
        """
        Получает громкость звуковых эффектов из настроек.
        
        :return: Значение громкости звуковых эффектов (от 0.0 до 1.0)
        """
        settings = self.load_settings()
        return settings.get("sfx_volume", self.default_settings["sfx_volume"])
        
    def set_sfx_volume(self, volume: float) -> None:
        """
        Устанавливает громкость звуковых эффектов в настройках.
        
        :param volume: Новое значение громкости звуковых эффектов (от 0.0 до 1.0)
        """
        settings = self.load_settings()
        settings["sfx_volume"] = volume
        self.save_settings(settings)