import abc
from baselogic.math import Vector2
from baselogic.colliders import Collider
from baselogic.render import RenderImage, PyrayRenderImage
from baselogic.objects import ImageObject



class AbstractTile(abc.ABC):

    @abc.abstractmethod
    def __init__(self, passibility: float, textures: list, path: str, name: str = "image", position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), scale: float | int = 1.0, z_index: int = 0, collider: Collider | None = int(), display: type[RenderImage] | None = PyrayRenderImage, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255), tags: set[str] = set()):
        pass

    @abc.abstractmethod
    def set_passibility(self, new_value):
        pass

    @abc.abstractmethod
    def get_passibility(self):
        pass

    @abc.abstractmethod
    def set_textures(self, new_textures):
        pass

    @abc.abstractmethod
    def get_textures(self):
        pass



class Tile(AbstractTile, ImageObject):
    def __init__(self, passibility: float, path: str, name: str = "image", position: Vector2 = Vector2(0, 0), size: Vector2 = Vector2(0, 0), scale: float | int = 1.0, z_index: int = 0, collider: Collider | None = int(), display: type[RenderImage] | None = PyrayRenderImage, is_active: bool = True, color: tuple[int] = (255, 255, 255, 255), tags: set[str] = set()):
        ImageObject.__init__(self, path, name, position, size, scale, z_index, collider, display, is_active, color, tags)
        self.__passibility = passibility

    def set_passibility(self, new_value):
        self.__passibility = new_value

    def get_passibility(self):
        return self.__passibility
    
    def set_textures(self, new_path):
        self.path = new_path

    def get_textures(self):
        return self.path