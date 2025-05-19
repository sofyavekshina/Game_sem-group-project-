'''Классы существ (особей)'''
#import sys
#import os
from abc import abstractmethod
from random import random as rand
#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from units import units
from baselogic.math import Vector2
from baselogic.objects import ImageObject
from mushrooms.get_coefficient import probability_per_frame
from baselogic.colliders import Collider
from baselogic.render import PyrayRenderImage
class Creature(ImageObject):
    '''абстрактный класс существа'''

    def __init__(self, **kwargs):
        '''конструктор

        Args:
            max_hp (int): максимальное кол-во здоровья
            speed (int): скорость передвижения (кл/с)
            restoring_speed (int): скорость восстановления (с/ед.)
            для всех остальных см. ImageObject
        '''
        #super().__init__(**kwargs)
        super().__init__(
            kwargs["path"],
            kwargs["name"],
            kwargs["pos"] * Vector2(16, 16),  # <- ВОТ ТУТ НУЖНО БУДЕТ ЕЩЕ ПОКОПАТЬСЯ
            #Vector2(0, 0),
            kwargs["scale"],
            kwargs["z_index"],
            Collider(Vector2(0, 0), Vector2(1, 1), 3, self),
            PyrayRenderImage,
            kwargs["is_active"],
            None,
            kwargs["tags"],
        )
        self.max_hp = kwargs["max_hp"]
        self.hp : int = self.max_hp
        self.speed = kwargs["speed"]
        self.restoring_speed = kwargs["restoring_speed"]

    def start(self):
        '''запуск'''
        ImageObject.start(self)
        self.hp = self.max_hp

    @abstractmethod
    def check(self):
        '''обновление'''

    @abstractmethod
    def update(self):
        '''проверка/тик'''

    def end(self):
        '''завершение'''
        ImageObject.end()

    def change_hp(self, delta_hp : int) -> None:
        '''изменение хп

        Args:
            delta_hp (int): на сколько единиц меняем хп
        '''
        self.hp += delta_hp
        if self.hp > self.max_hp:
            self.hp = self.max_hp
        elif self.hp < 0:
            self.hp = 0

    def get_hp(self) -> int:
        '''Получить хп

        Returns:
            int: хп сущности
        '''
        return self.hp

class Mushroom(Creature):
    '''абстрактный класс грибов'''
    coefficient_a : float
    def __init__(self, **kwargs):
        '''конструктор

        Args:
            см. Creature.__init__()
        '''
        self.actions = []
        self.__weapon: units.AbstractWeapon = kwargs["weapon"]
        kwargs["is_active"] = 1
        kwargs["scale"] = 1.0
        kwargs["z_index"] = 4
        kwargs["tags"] = {"mushroom", "unit"}
        kwargs["restoring_speed"] = 3
        super().__init__(**kwargs)
        self.is_aggresive : bool = False
        self.aggresive_probability : float = 5
        self.actions.append(units.MushroomAi())

    def start(self):
        '''запуск'''
        super().start()
        self.is_aggresive = False

    def check(self, aggresive_probability : float):
        '''обновление

        Args:
            aggresive_probability (float): вероятность особи стать агрессивным (см. документацию)
        '''
        self.aggresive_probability = aggresive_probability

    def update(self):
        '''проверка/тик'''
        for i in self.actions:
            i.tick(unit = self)
        if rand() < probability_per_frame(1, self.restoring_speed):
            self.change_hp(1)
        if self.is_aggresive:
            return
        if rand() < probability_per_frame(0.1, 3):
            self.is_aggresive = True

    def get_weapon(self):
        return self.__weapon

class Slider(Mushroom):
    '''гриб Ползун'''
    coefficient_a : float = 0.5
    def __init__(self, **kwargs):
        '''
        конструктор
        Args:
            см. Mushroom.__init__()
        '''
        kwargs["path"] = "textures/slider1.png"
        kwargs["max_hp"] = 1
        kwargs["speed"] = 3
        kwargs["name"] = "slider"
        #kwargs["display"] =    добавить, когда появится анимка
        super().__init__(**kwargs)

class Longlegger(Mushroom):
    '''гриб Долгоножка'''
    coefficient_a : float = 0.6
    name : str = "longlegger"
    def __init__(self, **kwargs):
        '''
        конструктор
        Args:
            см. Mushroom.__init__()
        '''
        kwargs["path"] = "textures/longlegger1.png"
        kwargs["max_hp"] = 20
        kwargs["speed"] = 7
        kwargs["name"] = "longlegger"
        kwargs["collider"] = Vector2(1, 1)
        kwargs["pos"] = Vector2(31, 31)
        kwargs["weapon"] = units.BaseWeapon(2, 0.5, 0.6, 15, "textures/test_p.bmp", 0, Vector2(8, 3), 1)
        #kwargs["display"] =    добавить, когда появится анимка
        super().__init__(**kwargs)

class Walker(Mushroom):
    '''гриб Ходок'''
    coefficient_a : float = 0 #0.4
    name : str = "walker"
    def __init__(self, **kwargs):
        '''
        конструктор
        Args:
            см. Mushroom.__init__()
        '''
        kwargs["path"] = "textures/walker1.png"
        kwargs["max_hp"] = 15
        kwargs["speed"] = 4
        kwargs["name"] = "walker"
        kwargs["collider"] = Vector2(1, 1)
        kwargs["pos"] = Vector2(31, 31)
        kwargs["weapon"] = units.BaseWeapon(1, 2, 0.8, 10, "textures/test_p.bmp", 0, Vector2(8, 3), 1)
        super().__init__(**kwargs)

class Smallcolony(Mushroom):
    '''гриб Малая-Колония'''
    coefficient_a : float = 0
    def __init__(self, **kwargs):
        '''
        конструктор
        Args:
            см. Mushroom.__init__()
        '''
        kwargs["path"] = "textures/smallcolony1.png"
        kwargs["max_hp"] = 5
        kwargs["speed"] = 3
        kwargs["name"] = "smallcolony"
        #kwargs["display"] =    добавить, когда появится анимка
        super().__init__(**kwargs)

class Middlecolony(Mushroom):
    '''гриб Средняя-Колония'''
    coefficient_a : float = 0.1
    def __init__(self, **kwargs):
        '''
        конструктор
        Args:
            см. Mushroom.__init__()
        '''
        kwargs["path"] = "textures/middlecolony1.png"
        kwargs["max_hp"] = 10
        kwargs["speed"] = 3
        kwargs["name"] = "middlecolony"
        #kwargs["display"] =    добавить, когда появится анимка
        super().__init__(**kwargs)

class Largecolony(Mushroom):
    '''гриб Большая-Колония'''
    coefficient_a : float = 0.2
    def __init__(self, **kwargs):
        '''
        конструктор
        Args:
            см. Mushroom.__init__()
        '''
        kwargs["path"] = "textures/largecolony1.png"
        kwargs["max_hp"] = 30
        kwargs["speed"] = 3
        kwargs["name"] = "largecolony"
        #kwargs["display"] =    добавить, когда появится анимка
        super().__init__(**kwargs)
