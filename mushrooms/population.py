''' Популяция'''
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from abc import ABC, abstractmethod
from random import random as rand
from get_coefficient import request, probability_per_frame
from creature import Creature, Slider, Longlegger, Walker, Smallcolony, Middlecolony, Largecolony

class AbstractPopulation(ABC):
    '''абстрактный класс популяции '''
    @abstractmethod
    def __init__(self, max_count_of_creatures : int):
        '''конструктор

        Args:
            max_count_of_creatures (int): максимальное кол-во особей данной популяции
        '''
        self.max_count_of_creatures : int = max_count_of_creatures
        self.creatures : dict[Creature : list[Creature]] = {}
        self.count = 0

    @abstractmethod
    def add(self, name, creature : Creature):
        '''добавление новой особи
        
        Args:
            name (str | Creature): вид особи (экземпляр какого класса)
            creature (Creature): сама особь
        '''
        self.count += 1
        self.creatures[name].append(creature)
        self.creatures[name][-1].start()

    @abstractmethod
    def delete(self, species : Creature, creature : Creature):
        '''удаление данной особи

        Args:
            species (Creature): вид особи (экземпляр какого класса)
            creature (Creature): сама особь
        '''

    @abstractmethod
    def update(self):
        '''обновление'''

    @abstractmethod
    def check(self):
        '''проверка/тик'''

    def get(self) ->  dict[Creature : list[Creature]]:
        '''получение всех особей'''
        return self.creatures


class MushroomPopulation(AbstractPopulation):
    '''грибная популяция '''
    def __init__(self):
        '''конструктор'''
        super().__init__(100)
        self.add_probability : int
        self.creatures[Slider] = []
        self.creatures[Longlegger] = []
        self.creatures[Walker] = []
        self.creatures[Largecolony] = []
        self.creatures[Middlecolony] = []
        self.creatures[Smallcolony] = []
        self.update()

    def add(self, **kwargs):
        '''добавление новой особи
        
        Args:
            pos
            z_index
            collider
            tags
        '''
        chance = rand()
        kwargs["restoring_speed"] = 3
        if chance < 0.15:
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
            super().add(Largecolony, creature)

    def delete(self, species : Creature, creature : Creature):
        '''удаление данной особи

        Args:
            species (Creature): вид особи (экземпляр какого класса)
            creature (Creature): сама особь
        '''
        index = self.creatures[species].index(creature)
        self.creatures[species][index].end()
        self.update()

    def update(self):
        '''обновление'''
        x = self.count / self.max_count_of_creatures
        self.add_probability = request("add", x = x)
        for species, creatures in self.creatures.items():
            aggresive_probability = request("aggression", a = species.coefficient_a, x = x)
            for creature in creatures:
                creature.update(aggresive_probability)

    def check(self, **kwargs):
        '''проверка/тик
        
        в kwargs'ах указать все необходимое для метода add
        '''
        if rand() < probability_per_frame(self.add_probability, 5):
            self.add(**kwargs)
            self.update()
        for species, creatures in self.creatures.items():
            for creature in creatures:
                if creature.is_alive():
                    creature.check()
                else:
                    self.delete(species, creature)
