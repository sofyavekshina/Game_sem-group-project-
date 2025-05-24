'''Текстуры'''
from typing import Self
import pyray


class TextureManager:
    '''класс для работы с текстурами'''
    __instance: Self | None = None

    def __new__(cls, textures: dict[str, 'pyray.Texture'] | None = None) -> Self:
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
            cls.__instance.__textures = textures or {}
        return cls.__instance

    def __init__(self):
        self.__textures: dict[str, 'pyray.Texture']

    def __getitem__(self, path: str):
        return self.__textures[path]

    def __setitem__(self, path: str, texture: 'pyray.Texture'):
        if path in self.__textures:
            return
        self.__textures[path] = texture

    def __del__(self):
        for i in self.__textures.values():
            pyray.unload_texture(i)

    def load(self, path: str):
        '''загрузить текстуру

        Args:
            path (str): путь к файлу
        '''
        if path in self.__textures:
            return
        image = pyray.load_image(path)
        self[path] = pyray.load_texture_from_image(image)
        pyray.unload_image(image)
        return self[path]
