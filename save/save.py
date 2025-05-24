'''Сохранения'''
import pickle
from baselogic import scene  # для работы pickle


class SaveManager:
    '''класс для работы с сохранениями'''
    def __init__(self, file: str):
        self.file = file

    def save_scene(self, scene):
        '''сохранить сцену'''
        with open(self.file, "wb") as f:
            pickle.dump(scene, f)

    def load_scene(self):
        '''загрузить сцену'''
        scene = None
        with open(self.file, "rb") as f:
            scene = pickle.load(f)
        return scene
