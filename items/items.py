from baselogic import objects


class AbstractItem(objects.ImageObject):
    def __init__(
        self,
        mass,
        path,
        name="unknown",
        position=...,
        scale=1,
        z_index=0,
        collider=...,
        is_active=True,
        color=...,
    ):
        super().__init__(path, position, scale, z_index, collider, is_active, color)
        self.mass = mass
        self.name = name
