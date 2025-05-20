import pickle
from baselogic import scene  # для работы pickle


class SaveManager:
    def __init__(self, file: str):
        self.file = file

    def save_scene(self, scene):
        with open(self.file, "wb") as f:
            pickle.dump(scene, f)

    def load_scene(self):
        scene = None
        with open(self.file, "rb") as f:
            scene = pickle.load(f)
        return scene
