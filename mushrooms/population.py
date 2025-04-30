import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


from units import units
from abc import ABC, abstractmethod
import pyray
from raylib import colors
from random import random as rand
from get_coefficient import request, probability_per_frame
from creature import *

class AbstractPopulation(ABC):
    @abstractmethod
    def __init__(self, max_count_of_creatures):
        self.max_count_of_creatures : int = max_count_of_creatures
        self.creatures : dict[Creature : list[Creature]] = {}
        self.count = 0

    @abstractmethod
    def add(self, name : str, creature : Creature):
        self.count += 1
        self.creatures[name].append(creature)
        self.creatures[name][-1].start()

    @abstractmethod
    def delete(self, species : Creature, creature : Creature):
        pass

    @abstractmethod
    def update(self, **kwargs):
        pass

    @abstractmethod
    def check(self):
        pass

    def get_list(self) -> list[Creature]:
        return self.creatures
    
    @abstractmethod
    def draw(self):
        pass
    

class MushroomPopulation(AbstractPopulation):
    def __init__(self):
        super().__init__(100)
        self.add_probability : int
        self.creatures[Slider] = []
        self.creatures[Longlegger] = []
        self.creatures[Walker] = []
        self.creatures[Largecolony] = []
        self.creatures[Middlecolony] = []
        self.creatures[Smallcolony] = []
        self.update()

    def add(self):
        chance = rand()
        if chance < 0.15:
            creature = Slider(3)
            super().add(Slider, creature)
        elif chance < 0.4:
            creature = Smallcolony(3)
            super().add(Smallcolony, creature)
        elif chance < 0.6:
            creature = Walker(3)
            super().add(Walker, creature)
        elif chance < 0.8:
            creature = Middlecolony(3)
            super().add(Middlecolony, creature)
        elif chance < 0.95:
            creature = Longlegger(3)
            super().add(Longlegger, creature)
        else:
            creature = Largecolony(3)
            super().add(Largecolony, creature)

    def delete(self, species : Creature, creature : Creature):
        for self.creatures[species] in creature:
            self.creatures.remove(creature)
            for type, list in creature.end().items():
                self.creatures[type].append(*list)
        self.update()

    def update(self):
        x = self.count / self.max_count_of_creatures
        self.add_probability = request("add", x = x)
        for species, creatures in self.creatures.items():
            aggresive_probability = request("aggression", a = species.coefficient_a, x = x)
            for creature in creatures:
                creature.update(aggresive_probability)

    def check(self):
        if rand() < probability_per_frame(self.add_probability, 5):
                self.add()
                self.update()
        for species, creatures in self.creatures.items():
            for creature in creatures:
                if creature.is_alive():
                    creature.check()
                else:
                    self.delete(species, creature)
            

    def get(self) -> dict[Creature : list[Creature]]:
        return self.creatures
    
    def draw(self):
        for species, creatures in self.creatures.items():
            for creature in creatures:
                creature.draw()

"""    
def main():
    # перед тем, как запустить файл, убедитесь, что находитесь в консоли в директории mushrooms
    P = MushroomPopulation()
    pyray.init_window(800, 600, 'test')
    pyray.set_target_fps(60)
    #time.sleep(5)
    while not pyray.window_should_close():
        pyray.begin_drawing()
        pyray.clear_background(colors.GREEN)
        P.draw()
        P.check()
        pyray.end_drawing()
    pyray.close_window()
if __name__ == '__main__':
    request("start")
    main()
    request("stop")
"""