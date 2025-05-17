from baselogic.scene import SceneManager
from buildings.buildings import Building
from units.units import BaseUnit


class Bomb(Building):
    blast_power: float = 3
    blast_radius: int = 5

    def update(self):
        square_dist = (
            self.blast_radius * self.field.tile_size.x
        ) ** 2  # оптимизация (корни сложно)
        for i in SceneManager().current_scene.objects:
            if not isinstance(i, BaseUnit):
                continue
            p1 = i.position
            p2 = self.position
            if (p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2 <= square_dist:
                i.change_hp(-self.blast_power)
        self.destory()

        # TODO: звук бубух


class SmallBomb(Bomb):
    blast_power = 1
    blast_radius = 3


class LargeBomb(Bomb):
    blast_radius = 7
    blast_power = 10
