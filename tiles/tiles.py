'''Тайлы'''
import abc
from baselogic.math import Vector2
from baselogic.colliders import Collider
from baselogic.render import PyrayRenderImagePro, RenderImagePro
from baselogic.objects import ProImageObject


class AbstractTile(abc.ABC):
    '''абстракция тайла'''
    @abc.abstractmethod
    def __init__(
        self,
        passability: float,
        textures: list,
        path: str,
        name: str = "image",
        position: Vector2 = Vector2(0, 0),
        size: Vector2 = Vector2(0, 0),
        scale: float | int = 1.0,
        z_index: int = 0,
        collider: Collider | None = Collider(Vector2(0, 0), Vector2(1, 1)),
        display: type[RenderImagePro] | None = PyrayRenderImagePro,
        is_active: bool = True,
        color: tuple[int] = (255, 255, 255, 255),
        tags: set[str] = None,
    ):
        pass

    @abc.abstractmethod
    def set_passability(self, new_value):
        '''установить проходимость тайла'''

    @abc.abstractmethod
    def get_passability(self):
        '''получить проходимость тайла'''

    @abc.abstractmethod
    def set_textures(self, new_textures):
        '''установить текстуру для тайла'''

    @abc.abstractmethod
    def get_textures(self):
        '''получить текстуру тайла'''


class Tile(ProImageObject, AbstractTile):
    '''класс тайла'''
    def __init__(
        self,
        passability: float,
        path: str,
        name: str = "image",
        position: Vector2 = Vector2(0, 0),
        size: Vector2 = Vector2(0, 0),
        origin_position: Vector2 = Vector2(0, 0),
        origin_size: Vector2 = Vector2(0, 0),
        rotation: float = 0,
        z_index: int = 0,
        collider: Collider | None = Collider(Vector2(0, 0), Vector2(1, 1)),
        display: type[RenderImagePro] | None = PyrayRenderImagePro,
        is_active: bool = True,
        color: tuple[int] = (255, 255, 255, 255),
        tags: set[str] = None,
    ) -> None:
        super().__init__(
            path,
            name,
            position,
            size,
            origin_position,
            origin_size,
            rotation,
            z_index,
            collider,
            display,
            is_active,
            color,
            tags,
        )
        self.__passability = passability

    def set_passability(self, new_value):
        self.__passability = new_value

    def get_passability(self):
        return self.__passability

    def set_textures(self, new_path):
        self.path = new_path

    def get_textures(self):
        return self.path
