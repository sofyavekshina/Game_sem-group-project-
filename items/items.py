'''Предметы'''
from baselogic import objects


class AbstractItem(objects.ImageObject):
    '''абстракция предмета'''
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
        super().__init__(
            path=path,
            position=position,
            scale=scale,
            z_index=z_index,
            collider=collider,
            is_active=is_active,
            color=color,
        )
        self.mass = mass
        self.name = name
