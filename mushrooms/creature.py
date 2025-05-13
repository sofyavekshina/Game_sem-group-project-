'''Классы существ (особей)'''
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from abc import abstractmethod
from random import random as rand
from units import units
from baselogic.objects import ImageObject
from get_coefficient import probability_per_frame

class Creature(units.AbstractUnit, ImageObject):
    '''абстрактный класс существа'''

    def __init__(self, **kwargs):
        '''конструктор

        Args:
            max_hp (int): максимальное кол-во здоровья
            speed (int): скорость передвижения (кл/с)
            restoring_speed (int): скорость восстановления (с/ед.)
            для всех остальных см. AbstractUnit и ImageObject
        '''
        super().__init__(kwargs["pos"])
        ImageObject.__init__(
            self,
            kwargs["path"],
            kwargs["name"],
            kwargs["pos"],
            kwargs["size"],
            kwargs["scale"],
            kwargs["z_index"],
            kwargs["collider"],
            kwargs["display"],
            kwargs["is_active"],
            [255, 255, 255, 255],
            kwargs["tags"],
        )
        self.hp : int
        self.max_hp = kwargs["max_hp"]
        self.speed = kwargs["speed"]
        self.restoring_speed = kwargs["restoring_speed"]

    def start(self):
        '''запуск'''
        ImageObject.start(self)
        self.hp = self.max_hp

    @abstractmethod
    def update(self):
        '''обновление'''

    @abstractmethod
    def check(self):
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

    def is_alive(self) -> bool:
        '''проверка, что существо живо

        Returns:
            bool: живо ли существо
        '''
        if self.get_hp() == 0:
            return False
        return True

class Mushroom(Creature):
    '''абстрактный класс грибов'''
    coefficient_a : float
    def __init__(self, **kwargs):
        '''конструктор

        Args:
            см. Creature.__init__()
        '''
        kwargs["is_active"] = 1
        kwargs["scale"] = 1.0
        super().__init__(**kwargs)
        self.is_aggresive : bool
        self.aggresive_probability : float
        self.actions.append(units.MushroomAi)

    def start(self):
        '''запуск'''
        super().start()
        self.is_aggresive = False

    def update(self, aggresive_probability : float):
        '''обновление

        Args:
            aggresive_probability (float): вероятность особи стать агрессивным (см. документацию)
        '''
        self.aggresive_probability = aggresive_probability

    def check(self):
        '''проверка/тик'''
        if rand() < probability_per_frame(1, self.restoring_speed):
            self.change_hp(1)
        if self.is_aggresive:
            return
        if rand() < probability_per_frame(self.aggresive_probability, 180):
            self.is_aggresive = True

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
        #kwargs["size"] =    пусть Олег напишет сюда продолжение
        super().__init__(**kwargs)

class Longlegger(Mushroom):
    '''гриб Долгоножка'''
    coefficient_a : float = 0.6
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
        #kwargs["display"] =    добавить, когда появится анимка
        #kwargs["size"] =    пусть Олег напишет сюда продолжение
        super().__init__(**kwargs)

class Walker(Mushroom):
    '''гриб Ходок'''
    coefficient_a : float = 0.4
    def __init__(self, **kwargs):
        '''
        конструктор
        Args:
            см. Mushroom.__init__()
        '''
        kwargs["path"] = "walker/slider1.png"
        kwargs["max_hp"] = 15
        kwargs["speed"] = 4
        kwargs["name"] = "walker"
        #kwargs["display"] =    добавить, когда появится анимка
        #kwargs["size"] =    пусть Олег напишет сюда продолжение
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
        #kwargs["size"] =    пусть Олег напишет сюда продолжение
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
        #kwargs["size"] =    пусть Олег напишет сюда продолжение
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
        #kwargs["size"] =    пусть Олег напишет сюда продолжение
        super().__init__(**kwargs)
