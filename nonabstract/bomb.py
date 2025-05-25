from baselogic.colliders import Collider
from baselogic.math import Vector2
from baselogic.render import PyrayRenderImage
from baselogic.scene import SceneManager
from buildings.buildings import Building
from units.units import BaseUnit, AbstractUnit, ImageObject
from logger.logger import Logger


class Bomb(Building):
    def __init__(
        self,
        path="",
        price=2,
        power=3,
        radius=5,
        size_tiles=Vector2(1, 1),
        is_active=False,
        color=None,
        tags=None,
    ):
        super().__init__(
            path,
            1,
            price,
            size_tiles,
            "bomb",
            1,
            0,
            Collider(),
            PyrayRenderImage,
            is_active,
            color,
            color,
            tags,
        )

        self.blast_radius = int(radius)
        self.blast_power = int(power)

    def update(self):
        square_dist = (
            self.blast_radius * self.field.tile_size.x
        ) ** 2  # оптимизация (корни сложно)
        for i in SceneManager().current_scene.objects:
            if not (isinstance(i, AbstractUnit) and "bad" in i.tags):
                continue
            p1 = i.position
            p2 = self.position
            if (p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2 <= square_dist:
                Logger().log_message(f"FINALLY: {i.name}")
                i.change_hp(-self.blast_power)
                Logger().log_message(i.get_hp())
        self.destroy()

        SceneManager().current_scene.objects.add(Explosion(position=self.position))
        # TODO: звук бубух


class Explosion(ImageObject):
    def __init__(
        self,
        path="textures/explosion.png",
        name="explosion",
        position=Vector2(),
        scale=1,
        z_index=1,
        collider=None,
        display=PyrayRenderImage,
        is_active=True,
        color=None,
        tags=None,
    ):
        super().__init__(
            path,
            name,
            position,
            scale,
            z_index,
            collider,
            display,
            is_active,
            color,
            tags,
        )
        self.life_ticks = 50

    def update(self):
        self.life_ticks -= 1
        if self.life_ticks <= 0:
            self.is_active = False
            self.add_tag("delete")
        return super().update()
