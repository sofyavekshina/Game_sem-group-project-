'''Шрифты'''
from typing import Self
import pyray


class FontSizeCollection:
    '''коллекция шрифтов'''
    def __init__(self, fonts: dict[int, 'pyray.Font'] | None = None):
        self.__fonts: dict[int, 'pyray.Font'] = fonts or {}

    def __del__(self):
        for i in self.__fonts.values():
            pyray.unload_font(i)

    def load(self, path: str, size: int):
        '''загрузить шрифт

        Args:
            path (str): путь к шрифту
            size (int): размер шрифтв
        '''
        if size in self:
            return self[size]
        self[size] = pyray.load_font_ex(path, int(size), None, 0)
        return self[size]

    def __getitem__(self, size: int):
        return self.__fonts[size]

    def __setitem__(self, size: int, font: 'pyray.Font'):
        if size in self:
            return
        self.__fonts[size] = font

    def __contains__(self, n: int):
        return n in self.__fonts


class FontManager:
    '''класс для работы со шрифтами'''
    __instance: Self | None = None

    def __new__(cls, fonts: dict[str, FontSizeCollection] | None = None) -> Self:
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
            cls.__instance.__fonts = fonts or {}
        return cls.__instance

    def __init__(self):
        self.__fonts: dict[str, dict[int, 'pyray.Font']]

    def __getitem__(self, path: str):
        return self.__fonts[path]

    def __setitem__(self, path: str, font: FontSizeCollection):
        if path in self.__fonts:
            return
        self.__fonts[path] = font

    def __del__(self):
        self.__fonts.clear()

    def load(self, path: str, fontsize: int):
        '''загрузить шрифт

        Args:
            path (str): путь к шрифту
            fontsize (int): размер шрифта
        '''
        if path not in self.__fonts:
            self[path] = FontSizeCollection()
        return self[path].load(path, fontsize)
