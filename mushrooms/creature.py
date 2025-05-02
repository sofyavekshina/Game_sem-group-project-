import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from units import units
from abc import ABC, abstractmethod
from copy import deepcopy
from dataclasses import dataclass
import pyray
from raylib import colors
from baselogic.objects import ImageObject
from baselogic.math import Vector2
from baselogic.scene import *
from math import sqrt
from random import randint
from random import random as rand
from units.action import AbstractAction
from items.items import AbstractItem
from get_coefficient import request, probability_per_frame

class Creature(units.AbstractUnit):
    def __init__(self, **kwargs):
        self.max_hp = kwargs["max_hp"]
        self.speed = kwargs["speed"]
        self.restoring_speed = kwargs["restoring_speed"]
    
    @abstractmethod
    def start(self):
        self.hp = self.max_hp

    @abstractmethod
    def update(self):
        pass

    @abstractmethod
    def check(self):
        pass

    @abstractmethod
    def end(self):
        pass
        
    def change_hp(self, delta_hp) -> None:
        self.hp += delta_hp
        if self.hp > self.max_hp:
            self.hp = self.max_hp
        elif self.hp < 0:
            self.hp = 0

    def get_hp(self) -> int:
        return self.hp
    
    def is_alive(self) -> bool:
        if self.get_hp() == 0: 
            return False
        return True

class Mushroom(Creature): # Не забыть добавить action'ы
    coefficient_a : float
    def __init__(self, restoring_speed, max_hp, speed):
        '''
        Args:
            restoring_speed (int): восстановление 1 хп за X секунд
        '''
        super().__init__(max_hp = max_hp, speed = speed, restoring_speed = restoring_speed)
        self.is_aggresive : bool
        self.aggresive_probability : float

    def start(self):
        super().start()
        self.is_aggresive = False
        self.x = randint(0, 750)
        self.y = randint(0, 550)

    def update(self, aggresive_probability):
        self.aggresive_probability = aggresive_probability
    
    def check(self):
        if rand() < probability_per_frame(1, self.restoring_speed):
                self.change_hp(1)
        if self.is_aggresive:
            return
        if rand() < probability_per_frame(self.aggresive_probability, 180):
                self.is_aggresive = True

    def end(self) -> dict[Creature : list[Creature]]:
        return {}
    
    @abstractmethod
    def draw(self, size): # НЕ ВХОДИТ В ФИНАЛЬНУЮ ВЕРСИЮ, НУЖЕН БЫЛ ДЛЯ ПРОВЕРКИ КОДА
        c = colors.GOLD
        if not self.is_aggresive: c = colors.BLUE
        else: c = colors.RED
        pyray.draw_rectangle(self.x, self.y, size, size, c)

class Slider(Mushroom): # Не забыть добавить action'ы
    coefficient_a : float = 0.5
    def __init__(self, restoring_speed):
        '''
        Args:
            restoring_speed (int): восстановление 1 хп за X секунд
        '''
        super().__init__(restoring_speed = restoring_speed, max_hp = 1, speed = 3)
    
    def draw(self):
        super().draw(5)

class Longlegger(Mushroom): # Не забыть добавить action'ы
    coefficient_a : float = 0.6
    def __init__(self, restoring_speed):
        '''
        Args:
            restoring_speed (int): восстановление 1 хп за X секунд
        '''
        super().__init__(restoring_speed = restoring_speed, max_hp = 20, speed = 7)

    def draw(self):
        super().draw(15)

class Walker(Mushroom): # Не забыть добавить action'ы
    coefficient_a : float = 0.4
    def __init__(self, restoring_speed):
        '''
        Args:
            restoring_speed (int): восстановление 1 хп за X секунд
        '''
        super().__init__(restoring_speed = restoring_speed, max_hp = 15, speed = 4)
    
    def draw(self):
        super().draw(10)

class Smallcolony(Mushroom): # Не забыть добавить action'ы
    coefficient_a : float = 0
    def __init__(self, restoring_speed):
        '''
        Args:
            restoring_speed (int): восстановление 1 хп за X секунд
        '''
        super().__init__(restoring_speed = restoring_speed, max_hp = 5, speed = 3)

    def draw(self):
        super().draw(20)

class Middlecolony(Mushroom): # Не забыть добавить action'ы
    coefficient_a : float = 0.1
    def __init__(self, restoring_speed):
        '''
        Args:
            restoring_speed (int): восстановление 1 хп за X секунд
        '''
        super().__init__(restoring_speed = restoring_speed, max_hp = 10, speed = 3)

    def end(self) -> dict[Creature : list[Creature]]:
        count = randint(2, 3)
        creatures = []
        for _ in range(count):
            creatures.append(Smallcolony(3))
        return {Smallcolony : creatures}
    
    def draw(self):
        super().draw(25)

class Largecolony(Mushroom): # Не забыть добавить action'ы
    coefficient_a : float = 0.2
    def __init__(self, restoring_speed):
        '''
        Args:
            restoring_speed (int): восстановление 1 хп за X секунд
        '''
        super().__init__(restoring_speed = restoring_speed, max_hp = 30, speed = 3)

    def end(self) -> dict[Creature : list[Creature]]:
        count = randint(2, 3)
        creatures = []
        for _ in range(count):
            creatures.append(Middlecolony(3))
        return {Middlecolony : creatures}
    
    def draw(self):
        super().draw(30)