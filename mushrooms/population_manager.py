''' Популяция'''
#import sys
#import os
#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from abc import ABC, abstractmethod
from random import random as rand
from mushrooms.get_coefficient import request, probability_per_frame
from mushrooms.creature import Creature, Walker, Longlegger #, Smallcolony, Middlecolony, Largecolony, Slider
from baselogic.math import Vector2Int, Vector2
from baselogic.colliders import Collider
from baselogic.scene import Scene

class AbstractPopulationManager(ABC):
    '''абстрактный класс слежки за популяцией '''
    @abstractmethod
    def __init__(self, max_count_of_creatures : int, scene : Scene):
        '''конструктор

        Args:
            max_count_of_creatures (int): максимальное кол-во особей данной популяции
            scene (Scene): сцена, для которой предназаначен этот менеджер
        '''
        self.max_count_of_creatures : int = max_count_of_creatures
        self.scene = scene
        self.species = []

    @abstractmethod
    def add(self, creature : Creature):
        '''добавление новой особи
        
        Args:
            creature (Creature): особь
        '''
        self.scene.objects.add(creature)
        #print("add")

    def delete(self, id : int):
        '''удаление данной особи

        Args:
            id (int): айди особи
        '''
        self.scene.objects.remove_by_id(id)

    @abstractmethod
    def update(self):
        '''обновление'''

    @abstractmethod
    def check(self):
        '''проверка/тик'''

class MushroomPopulationManager(AbstractPopulationManager):
    '''слежка за грибной популяцией '''
    def __init__(self, scene : Scene):
        '''конструктор'''
        super().__init__(100, scene) # <- Возможно, придется поменять 100 на поменьше
        self.add_probability : int
        self.species = [Walker, Longlegger]
        self.check()

    def add(self):
        '''добавление новой особи
        '''
        kwargs = {}
        kwargs["pos"] = Vector2(31, 31)
        chance = rand()
        creature : Creature
        if chance <= 0.5:
            creature = Walker(**kwargs)
        else:
            creature = Longlegger(**kwargs)
        creature.start()               # <- костыль??!
        super().add(creature)
        """if chance < 0.15:
            creature = Slider(**kwargs)
            super().add(Slider(), creature)
        elif chance < 0.4:
            creature = Smallcolony(**kwargs)
            super().add(Smallcolony, creature)
        elif chance < 0.6:
            creature = Walker(**kwargs)
            super().add(Walker, creature)
        elif chance < 0.8:
            creature = Middlecolony(**kwargs)
            super().add(Middlecolony, creature)
        elif chance < 0.95:
            creature = Longlegger(**kwargs)
            super().add(Longlegger, creature)
        else:
            creature = Largecolony(**kwargs)
            super().add(Largecolony, creature)"""

    def check(self):
        '''обновление'''
        list_of_mushrooms = self.scene.objects.get_all_by_tag("mushroom")
        count = len(list_of_mushrooms)
        x = count / self.max_count_of_creatures
        self.add_probability = request("add", x = x)
        for sp in self.species:
            aggresive_probability = request("aggression", a = sp.coefficient_a, x = x)
            list_of_sp = list_of_mushrooms.get_all_by_name(sp.name)
            for creature in list_of_sp:
                creature.check(aggresive_probability)

    def update(self):
        '''проверка/тик'''
        if rand() < probability_per_frame(self.add_probability, 5):
            self.add()
            self.check()
        for sp in self.species:
            list_of_sp = self.scene.objects.get_all_by_name(sp.name)
            for creature in list_of_sp:
                if creature.get_hp() <= 0:
                    self.delete(creature)
