from baselogic import objects
import os
import pyray
from copy import deepcopy
def texture_from_path(p:str):
    image = pyray.load_image(p)
    texture: pyray.Texture = pyray.load_texture_from_image(image)
    pyray.unload_image(image)
    return texture
class CircularBuffer:
    def __init__(self,l: list,offset:int=0):
        self.__l = l
        self.offset = offset
    def __getitem__(self,n:int):
        return self.__l[(n+self.offset)%len(self.__l)]
    def __len__(self): return len(self.__l)
    def progress(self): self.offset+=1
    def get(self): return self[0]
class AbstractUnit(objects.GameObject):
    texturefolder:str
    @classmethod
    def initialise_textures(cls):
        """Вызывается один раз после создания класса!!!"""
        cls.textures = CircularBuffer([texture_from_path(i) for i in os.listdir(cls.texturefolder)]) # один для класса
    def __init__(self, position, z_index = 0, collider = None, is_active = True, color = ...):
        super().__init__(position, z_index, collider, is_active, color)
        self.textureframe = 0
    def __del__(self):
        for i in self.textures: i.unload_texture()
    def draw(self):
        pyray.draw_texture_ex(self.textures[self.textureframe], (self.position.x, self.position.y), 0, self.scale, self.color)
        self.textureframe+=1