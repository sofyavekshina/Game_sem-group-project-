'''Анимация'''
import os
import pyray
from managers.textures import TextureManager
from baselogic.colliders import Collider, RectCollider
from baselogic.math import Vector2
from baselogic.objects import GameObject
from baselogic.render import PyrayRenderImage, RenderImage
manager = TextureManager()


class AnimatedObject(GameObject):
    '''анимационный объект или... (я хз, оставляйте комменты,
    а не сваливайте на других копаться в вашем коде)'''
    def __init__(self,
                path_to_folder: str,
                name: str = "image",
                position: Vector2 = Vector2(0, 0),
                size: Vector2 = Vector2(0, 0),
                scale: float | int = 1.0,
                z_index: int = 0,
                collider: Collider | None = int(),
                display: type[RenderImage] | None = PyrayRenderImage,
                is_active: bool = True,
                color: tuple[int] = (255, 255, 255, 255),
                tags: set[str] = None
        ) -> None:
        super().__init__(name, position, size, z_index, collider, display, is_active, color, tags)

        self.path: str = path_to_folder
        self.scale: float = float(scale)
        self.display: type[RenderImage] | None = display
        self.__image_paths = os.listdir(self.path)
        self.__frames = len(self.__image_paths)
        self.__time = 0
        self.__frame_secs = 0.5
        self.collider = collider # <- честно, без понятия почему да как, но pylint требует
        # к тому же зачем тогда мы получает collider??
        self.__texture_pointers = []

    def start(self):
        '''старт'''
        for i in self.image_paths:
            self.__texture_pointers.append(manager.load(i))

        if isinstance(self.collider, int):
            self.collider = RectCollider(size=Vector2(self.__get_texture().width * self.scale,
                                self.__get_texture().height * self.scale), z_index=self.z_index)
    def __get_frame_index(self):
        '''получить индекс кадра'''
        return (self.__time//self.__frame_secs)%self.__frames
    def __get_texture(self):
        '''получить текстурку'''
        return self.__texture_pointers[self.__get_frame_index()]
    def update(self):
        '''обновить'''
        self.__time += pyray.get_frame_time()
        self.size.x = self.__get_texture().width * self.scale
        self.size.y = self.__get_texture().height * self.scale
