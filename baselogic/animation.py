import os
import pyray
from baselogic.colliders import Collider, RectCollider
from baselogic.math import Vector2
from baselogic.objects import GameObject
from baselogic.render import PyrayRenderImage, RenderImage
from managers.textures import TextureManager
manager = TextureManager()


class AnimatedObject(GameObject):
    def __init__(self, path_to_folder: str, name: str = "image", position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), scale: float | int = 1.0, z_index: int = 0, collider: Collider | None = int(), display: type[RenderImage] | None = PyrayRenderImage, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255), tags: set[str] = set()) -> None:
        super().__init__(name, position, size, z_index, collider, display, is_active, color, tags)

        self.path: str = path_to_folder
        self.scale: float = float(scale)
        self.display: type[RenderImage] | None = display
        self.__image_paths = os.listdir(self.path)
        self.__frames = len(self.__image_paths)
        self.__time = 0
        self.__frame_secs = 0.5

        self.__texture_pointers = []
    
    def start(self):
        for i in self.image_paths:
            self.__texture_pointers.append(manager.load(i))

        if type(self.collider) is int:
            self.collider = RectCollider(size=Vector2(self.__get_texture().width * self.scale, self.__get_texture().height * self.scale), z_index=self.z_index)
    def __get_frame_index(self):
        return (self.__time//self.__frame_secs)%self.__frames
    def __get_texture(self):
        return self.__texture_pointers[self.__get_frame_index()]
    def update(self):
        self.__time += pyray.get_frame_time()
        self.size.x = self.__get_texture().width * self.scale
        self.size.y = self.__get_texture().height * self.scale