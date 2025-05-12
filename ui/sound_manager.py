"""
Модуль для управления звуками и их настройками.
"""
import pyray as pr
import json
import os
import shutil

# Пробуем импортировать AudioResourceManager для использования механизма загрузки аудио из базовой игры
try:
    from managers.audio import AudioResourceManager
    use_resource_manager = True
except ImportError:
    use_resource_manager = False

class SoundManager:
    """
    Менеджер звуков и настроек звука.
    """
    def __init__(self, settings_file: str = "sound_settings.json"):
        """
        Инициализирует менеджер звуков.
        
        Args:
            settings_file (str): Путь к файлу настроек звука.
        """
        self.settings_file = settings_file
        self.sounds = {}
        self.music = {}
        
        # Значения громкости по умолчанию
        self.default_settings = {
            "sound_volume": 0.8,
            "music_volume": 0.5,
            "master_volume": 1.0,
            "sound_enabled": True,
            "music_enabled": True
        }
        
        # Текущие настройки
        self.settings = self.default_settings.copy()
        
        # Загрузка настроек
        self.load_settings()
        
    def load_settings(self):
        """
        Загружает настройки звука из файла с расширенной проверкой целостности.
        Если основной файл поврежден, попытается использовать резервную копию.
        """
        loaded = False
        
        # Пытаемся загрузить основной файл настроек
        try:
            if os.path.exists(self.settings_file) and os.path.getsize(self.settings_file) > 0:
                with open(self.settings_file, "r") as file:
                    try:
                        loaded_settings = json.load(file)
                        
                        # Проверяем, что загружен словарь
                        if isinstance(loaded_settings, dict):
                            # Проверяем и обновляем только существующие ключи
                            for key, value in loaded_settings.items():
                                if key in self.settings:
                                    # Проверяем типы данных
                                    if key in ["sound_volume", "music_volume", "master_volume"]:
                                        try:
                                            self.settings[key] = float(value)
                                            # Ограничиваем значение диапазоном
                                            self.settings[key] = max(0.0, min(1.0, self.settings[key]))
                                        except (ValueError, TypeError):
                                            print(f"Предупреждение: неверный формат значения для {key}")
                                    elif key in ["sound_enabled", "music_enabled"]:
                                        try:
                                            self.settings[key] = bool(value)
                                        except (ValueError, TypeError):
                                            print(f"Предупреждение: неверный формат значения для {key}")
                                    else:
                                        # Для других неизвестных ключей
                                        self.settings[key] = value
                            
                            # Помечаем, что настройки успешно загружены
                            loaded = True
                    except json.JSONDecodeError:
                        print("Ошибка декодирования JSON в файле настроек")
                        
                    # Применяем загруженные настройки если загрузка прошла успешно
                    if loaded:
                        self.apply_settings()
        except Exception as e:
            print(f"Ошибка при загрузке основного файла настроек звука: {e}")
        
        # Если основной файл не загрузился, пытаемся использовать резервную копию
        if not loaded:
            backup_file = f"{self.settings_file}.bak"
            if os.path.exists(backup_file) and os.path.getsize(backup_file) > 0:
                try:
                    print(f"Пытаемся загрузить настройки из резервной копии {backup_file}")
                    with open(backup_file, "r") as file:
                        try:
                            loaded_settings = json.load(file)
                            
                            # Проверяем, что загружен словарь
                            if isinstance(loaded_settings, dict):
                                # Проверяем и обновляем только существующие ключи
                                for key, value in loaded_settings.items():
                                    if key in self.settings:
                                        # Проверяем типы данных
                                        if key in ["sound_volume", "music_volume", "master_volume"]:
                                            try:
                                                self.settings[key] = float(value)
                                                # Ограничиваем значение диапазоном
                                                self.settings[key] = max(0.0, min(1.0, self.settings[key]))
                                            except (ValueError, TypeError):
                                                print(f"Предупреждение: неверный формат значения для {key} в резервной копии")
                                        elif key in ["sound_enabled", "music_enabled"]:
                                            try:
                                                self.settings[key] = bool(value)
                                            except (ValueError, TypeError):
                                                print(f"Предупреждение: неверный формат значения для {key} в резервной копии")
                                        else:
                                            # Для других неизвестных ключей
                                            self.settings[key] = value
                                
                                # Применяем загруженные настройки
                                self.apply_settings()
                                
                                # Сохраняем восстановленные настройки в основной файл
                                self.save_settings()
                                
                                loaded = True
                        except json.JSONDecodeError:
                            print("Ошибка декодирования JSON в резервной копии файла настроек")
                except Exception as e:
                    print(f"Ошибка при загрузке резервной копии файла настроек: {e}")
        
        # Если ни основной файл, ни резервная копия не загрузились, используем настройки по умолчанию
        if not loaded:
            print("Используем настройки звука по умолчанию")
            self.settings = self.default_settings.copy()
            self.apply_settings()
            # Сохраняем настройки по умолчанию в файл
            self.save_settings()
    
    def save_settings(self):
        """
        Сохраняет настройки звука в файл.
        Включает дополнительные проверки безопасности и резервное копирование.
        """
        try:
            # Проверяем, что настройки - это словарь и содержит все необходимые поля
            if not isinstance(self.settings, dict):
                print("Ошибка: настройки должны быть словарем")
                self.settings = {
                    "sound_volume": 0.7,
                    "music_volume": 0.5,
                    "master_volume": 1.0,
                    "sound_enabled": True,
                    "music_enabled": True
                }
            
            # Проверяем наличие всех ключей
            required_keys = ["sound_volume", "music_volume", "master_volume", "sound_enabled", "music_enabled"]
            for key in required_keys:
                if key not in self.settings:
                    # Установим значения по умолчанию для отсутствующих ключей
                    default_values = {
                        "sound_volume": 0.7,
                        "music_volume": 0.5,
                        "master_volume": 1.0,
                        "sound_enabled": True,
                        "music_enabled": True
                    }
                    self.settings[key] = default_values[key]
            
            # Проверяем, существует ли директория для файла настроек
            settings_dir = os.path.dirname(self.settings_file)
            if settings_dir and not os.path.exists(settings_dir):
                os.makedirs(settings_dir, exist_ok=True)
            
            # Создаем резервную копию перед сохранением, если файл существует
            if os.path.exists(self.settings_file):
                backup_file = f"{self.settings_file}.bak"
                try:
                    shutil.copy2(self.settings_file, backup_file)
                except Exception as backup_error:
                    print(f"Предупреждение: не удалось создать резервную копию настроек: {backup_error}")
            
            # Сохраняем настройки в временный файл сначала
            temp_file = f"{self.settings_file}.tmp"
            with open(temp_file, "w") as file:
                json.dump(self.settings, file, indent=4)
            
            # Если временный файл успешно создан, переименовываем его в целевой файл
            os.replace(temp_file, self.settings_file)
            
            print(f"Настройки звука успешно сохранены в {self.settings_file}")
        except IOError as io_error:
            print(f"Ошибка ввода-вывода при сохранении настроек звука: {io_error}")
        except json.JSONDecodeError as json_error:
            print(f"Ошибка JSON при сохранении настроек звука: {json_error}")
        except Exception as e:
            print(f"Неожиданная ошибка при сохранении настроек звука: {e}")
    
    def apply_settings(self):
        """
        Применяет текущие настройки звука ко всем загруженным звукам и музыке.
        Включает обработку ошибок для надежной работы с аудио-ресурсами.
        """
        try:
            # Проверяем и получаем настройки с безопасными значениями по умолчанию
            master_volume = self.settings.get("master_volume", 1.0)
            sound_volume = self.settings.get("sound_volume", 0.7)
            music_volume = self.settings.get("music_volume", 0.5)
            sound_enabled = self.settings.get("sound_enabled", True)
            music_enabled = self.settings.get("music_enabled", True)
            
            # Убеждаемся, что значения находятся в допустимом диапазоне
            master_volume = max(0.0, min(1.0, float(master_volume)))
            sound_volume = max(0.0, min(1.0, float(sound_volume)))
            music_volume = max(0.0, min(1.0, float(music_volume)))
            
            # Устанавливаем общую громкость
            try:
                pr.set_master_volume(master_volume)
            except Exception as e:
                print(f"Ошибка при установке общей громкости: {e}")
            
            # Применяем настройки к загруженным звукам
            for sound_id, sound in list(self.sounds.items()):
                try:
                    if sound is None:
                        continue
                        
                    effective_volume = sound_volume if sound_enabled else 0.0
                    pr.set_sound_volume(sound, effective_volume)
                except Exception as e:
                    print(f"Ошибка при установке громкости для звука {sound_id}: {e}")
                    # Пробуем удалить проблемный звук из коллекции
                    if sound_id in self.sounds:
                        try:
                            # Попытка выгрузки перед удалением
                            pr.unload_sound(sound)
                        except:
                            pass
                        del self.sounds[sound_id]
            
            # Применяем настройки к загруженной музыке
            for music_id, music in list(self.music.items()):
                try:
                    if music is None:
                        continue
                        
                    effective_volume = music_volume if music_enabled else 0.0
                    pr.set_music_volume(music, effective_volume)
                except Exception as e:
                    print(f"Ошибка при установке громкости для музыки {music_id}: {e}")
                    # Пробуем удалить проблемную музыку из коллекции
                    if music_id in self.music:
                        try:
                            # Попытка выгрузки перед удалением
                            pr.unload_music_stream(music)
                        except:
                            pass
                        del self.music[music_id]
        except Exception as e:
            print(f"Ошибка при применении настроек звука: {e}")
    
    def load_sound(self, sound_id: str, file_path: str):
        """
        Загружает звук в память.
        
        Args:
            sound_id (str): Идентификатор звука.
            file_path (str): Путь к файлу звука.
        """
        # Пробуем использовать AudioResourceManager, если доступен
        sound = None
        
        try:
            if use_resource_manager:
                try:
                    audio_manager = AudioResourceManager()
                    sound = audio_manager.load_sound(file_path)
                    print(f"Звук {sound_id} загружен через AudioResourceManager")
                except Exception as rm_error:
                    print(f"Не удалось загрузить звук через AudioResourceManager: {rm_error}")
                    sound = None
                    
            # Если AudioResourceManager недоступен или произошла ошибка, используем стандартный метод
            if sound is None:
                sound = pr.load_sound(file_path)
                
            # Сохраняем звук в коллекции
            self.sounds[sound_id] = sound
            
            # Применяем текущие настройки к новому звуку
            if self.settings["sound_enabled"]:
                volume = self.settings["sound_volume"]
            else:
                volume = 0.0
            pr.set_sound_volume(sound, volume)
            
            return sound
        except Exception as e:
            print(f"Ошибка при загрузке звука {file_path}: {e}")
            return None
    
    def load_music(self, music_id: str, file_path: str):
        """
        Загружает музыку в память.
        
        Args:
            music_id (str): Идентификатор музыки.
            file_path (str): Путь к файлу музыки.
        """
        # Пробуем использовать AudioResourceManager, если доступен
        music = None
        
        try:
            if use_resource_manager:
                try:
                    audio_manager = AudioResourceManager()
                    music = audio_manager.load_music(file_path)
                    print(f"Музыка {music_id} загружена через AudioResourceManager")
                except Exception as rm_error:
                    print(f"Не удалось загрузить музыку через AudioResourceManager: {rm_error}")
                    music = None
                    
            # Если AudioResourceManager недоступен или произошла ошибка, используем стандартный метод
            if music is None:
                music = pr.load_music_stream(file_path)
                
            # Сохраняем музыку в коллекции
            self.music[music_id] = music
            
            # Применяем текущие настройки к новой музыке
            if self.settings["music_enabled"]:
                volume = self.settings["music_volume"]
            else:
                volume = 0.0
            pr.set_music_volume(music, volume)
            
            return music
        except Exception as e:
            print(f"Ошибка при загрузке музыки {file_path}: {e}")
            return None
    
    def play_sound(self, sound_id: str):
        """
        Безопасно воспроизводит звук с обработкой ошибок.
        
        Args:
            sound_id (str): Идентификатор звука.
        """
        try:
            # Проверка входных параметров
            if not isinstance(sound_id, str) or not sound_id:
                print(f"Ошибка: Некорректный звуковой идентификатор: {sound_id}")
                return
                
            # Проверка настроек и наличия звука
            sound_enabled = self.settings.get("sound_enabled", True)
            if not sound_enabled:
                return
                
            if sound_id not in self.sounds:
                print(f"Предупреждение: Звук с идентификатором '{sound_id}' не найден")
                return
                
            sound = self.sounds.get(sound_id)
            if sound is None:
                print(f"Предупреждение: Звук с идентификатором '{sound_id}' равен None")
                return
                
            # Воспроизведение звука
            pr.play_sound(sound)
        except Exception as e:
            print(f"Ошибка при воспроизведении звука '{sound_id}': {e}")
    
    def play_music(self, music_id: str):
        """
        Безопасно воспроизводит музыку с обработкой ошибок.
        
        Args:
            music_id (str): Идентификатор музыки.
        """
        try:
            # Проверка входных параметров
            if not isinstance(music_id, str) or not music_id:
                print(f"Ошибка: Некорректный музыкальный идентификатор: {music_id}")
                return
                
            # Проверка настроек и наличия музыки
            music_enabled = self.settings.get("music_enabled", True)
            if not music_enabled:
                return
                
            if music_id not in self.music:
                print(f"Предупреждение: Музыка с идентификатором '{music_id}' не найдена")
                return
                
            music = self.music.get(music_id)
            if music is None:
                print(f"Предупреждение: Музыка с идентификатором '{music_id}' равна None")
                return
                
            # Проверяем, не воспроизводится ли уже музыка
            if pr.is_music_stream_playing(music):
                return
                
            # Воспроизведение музыки
            pr.play_music_stream(music)
        except Exception as e:
            print(f"Ошибка при воспроизведении музыки '{music_id}': {e}")
    
    def update_music(self):
        """
        Обновляет воспроизведение музыки. Должно вызываться в основном цикле.
        """
        try:
            for music in self.music.values():
                if music is not None:
                    pr.update_music_stream(music)
        except Exception as e:
            print(f"Ошибка при обновлении музыки: {e}")
    
    def stop_music(self, music_id: str = None):
        """
        Останавливает воспроизведение музыки.
        
        Args:
            music_id (str, optional): Идентификатор музыки. Если None, останавливает всю музыку.
        """
        try:
            if music_id is None:
                for music in self.music.values():
                    if music is not None:
                        pr.stop_music_stream(music)
            elif music_id in self.music and self.music[music_id] is not None:
                pr.stop_music_stream(self.music[music_id])
        except (AttributeError, KeyError) as e:
            print(f"Ошибка при остановке музыки: {e}")
    
    def set_sound_volume(self, volume: float):
        """
        Устанавливает громкость звуков.
        
        Args:
            volume (float): Громкость от 0.0 до 1.0.
        """
        try:
            # Проверяем тип данных и приводим к float при необходимости
            if volume is None:
                volume = 0.7  # Значение по умолчанию
            else:
                try:
                    volume = float(volume)
                except (ValueError, TypeError):
                    volume = 0.7  # Значение по умолчанию при ошибке приведения типов
            
            # Ограничиваем значение диапазоном 0.0 - 1.0
            self.settings["sound_volume"] = max(0.0, min(1.0, volume))
            self.apply_settings()
            self.save_settings()
        except Exception as e:
            print(f"Ошибка при установке громкости звуков: {e}")
            # Восстанавливаем безопасное значение при ошибке
            self.settings["sound_volume"] = 0.7
    
    def set_music_volume(self, volume: float):
        """
        Устанавливает громкость музыки.
        
        Args:
            volume (float): Громкость от 0.0 до 1.0.
        """
        try:
            # Проверяем тип данных и приводим к float при необходимости
            if volume is None:
                volume = 0.5  # Значение по умолчанию
            else:
                try:
                    volume = float(volume)
                except (ValueError, TypeError):
                    volume = 0.5  # Значение по умолчанию при ошибке приведения типов
            
            # Ограничиваем значение диапазоном 0.0 - 1.0
            self.settings["music_volume"] = max(0.0, min(1.0, volume))
            self.apply_settings()
            self.save_settings()
        except Exception as e:
            print(f"Ошибка при установке громкости музыки: {e}")
            # Восстанавливаем безопасное значение при ошибке
            self.settings["music_volume"] = 0.5
    
    def set_master_volume(self, volume: float):
        """
        Устанавливает общую громкость.
        
        Args:
            volume (float): Громкость от 0.0 до 1.0.
        """
        try:
            # Проверяем тип данных и приводим к float при необходимости
            if volume is None:
                volume = 1.0  # Значение по умолчанию
            else:
                try:
                    volume = float(volume)
                except (ValueError, TypeError):
                    volume = 1.0  # Значение по умолчанию при ошибке приведения типов
            
            # Ограничиваем значение диапазоном 0.0 - 1.0
            self.settings["master_volume"] = max(0.0, min(1.0, volume))
            self.apply_settings()
            self.save_settings()
        except Exception as e:
            print(f"Ошибка при установке общей громкости: {e}")
            # Восстанавливаем безопасное значение при ошибке
            self.settings["master_volume"] = 1.0
    
    def toggle_sound(self, enabled: bool = None):
        """
        Включает/выключает звуки.
        
        Args:
            enabled (bool, optional): Если указано, устанавливает конкретное значение.
                Если не указано, переключает текущее значение.
        """
        try:
            # Безопасно переключаем значение
            if enabled is None:
                # Используем get с безопасным значением по умолчанию
                current_value = self.settings.get("sound_enabled", True)
                self.settings["sound_enabled"] = not current_value
            else:
                # Приводим к bool в случае иного типа
                try:
                    self.settings["sound_enabled"] = bool(enabled)
                except (ValueError, TypeError):
                    # В случае ошибки, используем безопасное значение
                    self.settings["sound_enabled"] = True
            
            # Применяем и сохраняем настройки
            self.apply_settings()
            self.save_settings()
        except Exception as e:
            print(f"Ошибка при переключении звуков: {e}")
            # Восстанавливаем безопасное значение при ошибке
            self.settings["sound_enabled"] = True
    
    def toggle_music(self, enabled: bool = None):
        """
        Включает/выключает музыку.
        
        Args:
            enabled (bool, optional): Если указано, устанавливает конкретное значение.
                Если не указано, переключает текущее значение.
        """
        try:
            # Безопасно переключаем значение
            if enabled is None:
                # Используем get с безопасным значением по умолчанию
                current_value = self.settings.get("music_enabled", True)
                self.settings["music_enabled"] = not current_value
            else:
                # Приводим к bool в случае иного типа
                try:
                    self.settings["music_enabled"] = bool(enabled)
                except (ValueError, TypeError):
                    # В случае ошибки, используем безопасное значение
                    self.settings["music_enabled"] = True
            
            # Применяем и сохраняем настройки
            self.apply_settings()
            self.save_settings()
            
            # Если музыка выключена, останавливаем все музыкальные потоки
            if not self.settings["music_enabled"]:
                try:
                    self.stop_music()
                except Exception as e:
                    print(f"Ошибка при остановке музыки: {e}")
        except Exception as e:
            print(f"Ошибка при переключении музыки: {e}")
            # Восстанавливаем безопасное значение при ошибке
            self.settings["music_enabled"] = True
    
    def get_settings(self):
        """
        Возвращает текущие настройки звука.
        
        Returns:
            dict: Словарь с настройками звука.
        """
        return self.settings.copy()
    
    def reset_settings(self):
        """
        Сбрасывает настройки звука на значения по умолчанию.
        """
        try:
            # Безопасно копируем настройки по умолчанию
            if hasattr(self, 'default_settings') and isinstance(self.default_settings, dict):
                self.settings = self.default_settings.copy()
            else:
                # В случае отсутствия default_settings создаем стандартные настройки
                self.settings = {
                    "sound_volume": 0.7,
                    "music_volume": 0.5,
                    "master_volume": 1.0,
                    "sound_enabled": True,
                    "music_enabled": True
                }
                
            # Применяем и сохраняем настройки
            self.apply_settings()
            self.save_settings()
            
            print("Настройки звука успешно сброшены")
        except Exception as e:
            print(f"Ошибка при сбросе настроек звука: {e}")
            # Создаем минимальные настройки при критической ошибке
            self.settings = {
                "sound_volume": 0.7,
                "music_volume": 0.5,
                "master_volume": 1.0,
                "sound_enabled": True,
                "music_enabled": True
            }
        
    def unload_resources(self):
        """
        Безопасно выгружает все звуки и музыку из памяти с подробной обработкой ошибок.
        Метод гарантирует очистку ресурсов и корректное завершение работы.
        Интегрирован с AudioResourceManager, если доступен.
        """
        # Сохраняем настройки перед выгрузкой (на случай сбоя)
        try:
            self.save_settings()
        except Exception as e:
            print(f"Предупреждение: ошибка при сохранении настроек перед выгрузкой ресурсов: {e}")
            
        # Пробуем использовать AudioResourceManager если доступен
        audio_manager = None
        if use_resource_manager:
            try:
                audio_manager = AudioResourceManager()
            except Exception as rm_error:
                print(f"Не удалось получить AudioResourceManager для выгрузки: {rm_error}")
                audio_manager = None
        
        # Обработка звуковых ресурсов
        sound_errors = []
        try:
            # Создаем копию списка ключей, чтобы избежать ошибок при итерации и удалении
            sound_ids = list(self.sounds.keys())
            
            for sound_id in sound_ids:
                try:
                    sound = self.sounds.get(sound_id)
                    if sound is not None:
                        try:
                            # Попытка выгрузить звук через аудио менеджер базовой игры
                            if audio_manager is not None:
                                try:
                                    audio_manager.unload_sound(sound)
                                    print(f"Звук {sound_id} выгружен через AudioResourceManager")
                                except Exception as rm_error:
                                    print(f"Не удалось выгрузить звук через AudioResourceManager: {rm_error}")
                                    # Если ошибка, то используем стандартный метод
                                    pr.unload_sound(sound)
                            else:
                                # Используем стандартный метод, если аудио менеджер недоступен
                                pr.unload_sound(sound)
                                
                            # Удаляем из коллекции
                            del self.sounds[sound_id]
                        except Exception as e:
                            sound_errors.append((sound_id, str(e)))
                            print(f"Ошибка при выгрузке звука '{sound_id}': {e}")
                except Exception as e:
                    sound_errors.append((sound_id, str(e)))
                    print(f"Неожиданная ошибка при работе со звуком '{sound_id}': {e}")
            
            # Очистка оставшихся звуков, если такие есть
            if self.sounds:
                self.sounds.clear()
                print("Принудительная очистка звуковой коллекции")
                
        except Exception as e:
            print(f"Критическая ошибка при выгрузке звуков: {e}")
            # В случае критической ошибки, пытаемся сбросить коллекцию
            try:
                self.sounds = {}
            except:
                pass
        
        # Обработка музыкальных ресурсов
        music_errors = []
        try:
            # Создаем копию списка ключей, чтобы избежать ошибок при итерации и удалении
            music_ids = list(self.music.keys())
            
            for music_id in music_ids:
                try:
                    music = self.music.get(music_id)
                    if music is not None:
                        try:
                            # Сначала останавливаем музыку, если она играет
                            if pr.is_music_stream_playing(music):
                                pr.stop_music_stream(music)
                            
                            # Попытка выгрузить музыку через аудио менеджер базовой игры
                            if audio_manager is not None:
                                try:
                                    audio_manager.unload_music(music)
                                    print(f"Музыка {music_id} выгружена через AudioResourceManager")
                                except Exception as rm_error:
                                    print(f"Не удалось выгрузить музыку через AudioResourceManager: {rm_error}")
                                    # Если ошибка, то используем стандартный метод
                                    pr.unload_music_stream(music)
                            else:
                                # Используем стандартный метод, если аудио менеджер недоступен
                                pr.unload_music_stream(music)
                                
                            # Удаляем из коллекции
                            del self.music[music_id]
                        except Exception as e:
                            music_errors.append((music_id, str(e)))
                            print(f"Ошибка при выгрузке музыки '{music_id}': {e}")
                except Exception as e:
                    music_errors.append((music_id, str(e)))
                    print(f"Неожиданная ошибка при работе с музыкой '{music_id}': {e}")
            
            # Очистка оставшейся музыки, если такая есть
            if self.music:
                self.music.clear()
                print("Принудительная очистка музыкальной коллекции")
                
        except Exception as e:
            print(f"Критическая ошибка при выгрузке музыки: {e}")
            # В случае критической ошибки, пытаемся сбросить коллекцию
            try:
                self.music = {}
            except:
                pass
        
        # Итоговый отчет
        if sound_errors or music_errors:
            print(f"Произошли ошибки при выгрузке ресурсов: {len(sound_errors)} звуков, {len(music_errors)} музыки")
        else:
            print("Все звуковые ресурсы успешно выгружены")