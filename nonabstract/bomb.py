from baselogic.scene import SceneManager
from buildings.buildings import Building
from units.units import BaseUnit, AbstractUnit, ImageObject
from logger.logger import Logger


class Bomb(Building):
    blast_power: float = 3
    blast_radius: int = 5

    def update(self):
        square_dist = (
            self.blast_radius * self.field.tile_size.x
        ) ** 2  # оптимизация (корни сложно)
        for i in SceneManager().current_scene.objects:
            print(i.name)
            if not isinstance(i, AbstractUnit):
                continue
            print(f"finally: {i.name}")
            p1 = i.position
            p2 = self.position
            if (p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2 <= square_dist:
                Logger().log_message(f"FINALLY: {i.name}", end = "")
                i.change_hp(-self.blast_power)
                Logger().log_message(i.get_hp())
        self.destroy()

        SceneManager().current_scene.objects.add(Explosion())
        # TODO: звук бубух


class SmallBomb(Bomb):
    blast_power = 1
    blast_radius = 3


class LargeBomb(Bomb):
    blast_radius = 7
    blast_power = 10


class Explosion(ImageObject):
    def __init__(self, path = "textures/explosion.png", name = "explosion", position = ..., scale = 1, z_index = 0, collider = ..., display = ..., is_active = True, color = None, tags = None):
        super().__init__(path, name, position, scale, z_index, collider, display, is_active, color, tags)
        self.life_ticks = 50
    def update(self):
        self.life_ticks-=1
        if self.life_ticks<=0:
            self.is_active = False
            self.add_tag("delete")
        return super().update()