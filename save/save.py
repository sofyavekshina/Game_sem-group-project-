'''Сохранения'''
import pickle
import os
import json
import datetime
from baselogic import scene  # для работы pickle


class SaveManager:
    '''класс для работы с сохранениями'''
    def __init__(self, file: str):
        self.file = file
        # Создаем директорию, если её не существует
        save_dir = os.path.dirname(self.file)
        if save_dir and not os.path.exists(save_dir):
            os.makedirs(save_dir)

    def save_scene(self, scene, additional_data=None):
        '''сохранить сцену с дополнительными данными'''
        save_data = {
            'scene': scene,
            'metadata': additional_data or {},
            'timestamp': datetime.datetime.now().timestamp(),
            'date': datetime.datetime.now().strftime("%d.%m.%Y %H:%M")
        }
        
        with open(self.file, "wb") as f:
            pickle.dump(save_data, f)
        
        # Сохраняем также метаданные в JSON для легкого доступа
        metadata_file = f"{self.file}.meta.json"
        with open(metadata_file, "w") as f:
            metadata = {
                'timestamp': save_data['timestamp'],
                'date': save_data['date']
            }
            
            # Добавляем дополнительные данные, если они есть
            if additional_data:
                metadata.update(additional_data)
                
            json.dump(metadata, f, indent=4)
            
        return True

    def load_scene(self):
        '''загрузить сцену с дополнительными данными'''
        if not os.path.exists(self.file):
            return None, None
            
        try:
            with open(self.file, "rb") as f:
                save_data = pickle.load(f)
                
            # Поддержка старого формата
            if isinstance(save_data, dict) and 'scene' in save_data:
                return save_data['scene'], save_data.get('metadata', {})
            else:
                # Старый формат, где сохранялась только сцена
                return save_data, {}
        except Exception as e:
            print(f"Ошибка при загрузке сохранения {self.file}: {e}")
            return None, None

    def get_metadata(self):
        '''Получить метаданные сохранения без загрузки всей сцены'''
        metadata_file = f"{self.file}.meta.json"
        if os.path.exists(metadata_file):
            try:
                with open(metadata_file, "r") as f:
                    return json.load(f)
            except Exception as e:
                print(f"Ошибка при чтении метаданных {metadata_file}: {e}")
                
        # Если файл метаданных не существует или произошла ошибка, 
        # пытаемся извлечь метаданные из основного файла сохранения
        try:
            if os.path.exists(self.file):
                _, metadata = self.load_scene()
                return metadata
        except Exception:
            pass
            
        return {}
        
    @staticmethod
    def get_save_files(directory):
        '''Получить список всех файлов сохранений в директории'''
        if not os.path.exists(directory):
            return []
            
        saves = []
        for filename in os.listdir(directory):
            # Поддерживаем как .sav, так и .json файлы для совместимости
            if (filename.endswith('.sav') or filename.endswith('.json')) and not filename.endswith('.meta.json'):
                full_path = os.path.join(directory, filename)
                saves.append(full_path)
                
        return saves
