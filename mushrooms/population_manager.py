''' Популяция'''
#import sys
#import os
#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from abc import ABC, abstractmethod
from random import random as rand
from random import randint
from mushrooms.get_coefficient import request, probability_per_frame
from mushrooms.creature import Creature, Walker, Longlegger, Slider #, Smallcolony, Middlecolony, Largecolony
from baselogic.math import Vector2, Vector2Int
from baselogic.scene import Scene
from baselogic.render import PyrayRenderImage, Render

def find_spawn(scene1) -> Vector2:
    '''находит клетку, где мог бы заспавнится гриб
    Return (Vector2): координата клетки
    
    Я не знаю, почему это не работает с камерой, но я оставляю в знак попытки'''
    field = scene1.objects.get_first_by_name("field")
    max_x = field.field_size.x
    max_y = field.field_size.y
    passmap = field.get_map()
    while True:
        vector = Vector2Int(randint(0, max_x - 1), randint(0, max_y - 1))
        #gameobject = GameObject(position=vector, collider=Collider(position=vector), size=Vector2(1, 1))
        #if not g_field.scene1.camera.check_object(gameobject) and passmap[vector.x][vector.y] == 1:
        if passmap[vector.x][vector.y] == 1:
            #print(str(vector))
            return Vector2(vector.x, vector.y)

class AbstractPopulationManager(ABC):
    '''абстрактный класс слежки за популяцией '''
    @abstractmethod
    def __init__(self, max_count_of_creatures : int, scene : Scene, display : Render):
        '''конструктор

        Args:
            max_count_of_creatures (int): максимальное кол-во особей данной популяции
            scene (Scene): сцена, для которой предназаначен этот менеджер
            display (Render): рендер изображений
        '''
        self.max_count_of_creatures : int = max_count_of_creatures
        self.scene = scene
        self.display = display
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
    def check(self):
        '''обновление'''

    @abstractmethod
    def update(self):
        '''проверка/тик'''

class MushroomPopulationManager(AbstractPopulationManager):
    '''слежка за грибной популяцией '''
    def __init__(self,  max_count_of_creatures : int, scene : Scene):
        '''конструктор'''
        super().__init__(max_count_of_creatures, scene, PyrayRenderImage) # <- Возможно, придется поменять 100 на поменьше
        self.add_probability : int
        self.species = [Slider, Walker, Longlegger]
        self.check()

    def add(self):
        '''добавление новой особи '''
        position : Vector2 = find_spawn(self.scene)
        chance = rand()
        creature : Creature
        if chance <= 0.4: # 40%
            creature = Walker(self.display, position)
        elif chance <= 0.7: # 30%
            creature = Longlegger(self.display, position)
        else: # 30%
            creature = Slider(self.display, position)
        #creature.start()               # <- костыль??!
        super().add(creature)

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
