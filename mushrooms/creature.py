'''Классы существ (особей)'''
#import sys
#import os
from abc import abstractmethod
from random import random as rand
#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from baselogic.fps import FPSmanager
from baselogic.scene import SceneManager
from healthbar.healthbar import HealthBar
from units import units
from baselogic.math import Vector2
from baselogic.objects import ImageObject
from mushrooms.get_coefficient import probability_per_frame
from baselogic.colliders import Collider
from baselogic.render import PyrayRenderImage
from baselogic.render import PyrayRenderImage, Render
import g_field
class Creature(ImageObject, units.AbstractUnit):
    '''абстрактный класс существа'''

    def __init__(self, **kwargs):
        '''конструктор

        Args:
            max_hp (int): максимальное кол-во здоровья
            speed (int): скорость передвижения (кл/с)
            restoring_speed (int): скорость восстановления (с/ед.)
            для всех остальных см. ImageObject/AbstractUnit
        '''
        #super().__init__(**kwargs)
        tile_size = g_field.scene1.objects.get_first_by_name("field").tile_size
        self.max_hp = kwargs["max_hp"]
        self.hp : int = self.max_hp
        self.speed = kwargs["speed"]
        self.restoring_speed = 1 #kwargs["restoring_speed"]
        self.collider = kwargs["collider"]
        self.health_bar: HealthBar = None
        self.normal_color = [255, 255, 255, 200]
        self.death_color = [255, 0, 0, 200]
        units.AbstractUnit.__init__(
            self,
            kwargs["pos"] * tile_size
        )
        ImageObject.__init__(
            self,
            kwargs["path"],
            kwargs["name"],
            kwargs["pos"] * tile_size,
            kwargs["scale"],
            kwargs["z_index"],
            kwargs["collider"],
            kwargs["display"],
            kwargs["is_active"],
            self.normal_color,
            kwargs["tags"],
        )

    def start(self):
        '''запуск'''
        ImageObject.start(self)
        self.hp = self.max_hp
        self.health_bar = HealthBar(self.max_hp, self.hp)
        SceneManager().current_scene.objects.add(self.health_bar, False)

    @abstractmethod
    def check(self):
        '''обновление'''

    @abstractmethod
    def update(self):
        '''проверка/тик'''
        if FPSmanager().rare_tick():
            self.color = self.normal_color
        self.health_bar.position = Vector2(
            self.position.x + self.size.x / 2 - self.health_bar.size.x / 2,
            self.position.y + self.size.y #+ 5,
        )

    def end(self):
        '''завершение'''
        ImageObject.end(self)
        self.health_bar.end()
        self.add_tag("delete")

    def change_hp(self, delta_hp : int) -> None:
        '''изменение хп

        Args:
            delta_hp (int): на сколько единиц меняем хп
        '''
        #print(f"CHANGE {self.name} ", end = "")
        self.hp += delta_hp
        self.health_bar.health = self.hp
        if self.hp > self.max_hp:
            self.hp = self.max_hp
        elif self.hp < 0:
            self.hp = 0
        
        if delta_hp < 0:
            self.color = self.death_color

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
        kwargs["is_active"] = True
        kwargs["z_index"] = 0
        kwargs["tags"] = {"mushroom", "unit", "bad"}
        kwargs["restoring_speed"] = 3
        kwargs["collider"] = Collider(Vector2(0, 0), Vector2(1, 1), kwargs["z_index"], self)
        kwargs["speed"] += rand()   # для разнообразия
        self.__weapon: units.AbstractWeapon = units.BaseWeapon(
            kwargs["projectile_damage"],
            kwargs["projectile_rate"],
            kwargs["projectile_hit_probability"],
            10,
            "textures/test_p.png",
            kwargs["z_index"],
            Vector2(0, 0),
            1,
            {"bad", "mushroom"},
            PyrayRenderImage
        )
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
        super().update()
        if self.hp <= 0:
            self.end()
        for i in self.actions:
            i.tick(unit = self)
        #if rand() < probability_per_frame(1, self.restoring_speed):
        #    self.change_hp(1)
        if self.is_aggresive:
            return
        if rand() < probability_per_frame(0.1, 3):
            self.is_aggresive = True

    def get_weapon(self):
        return self.__weapon

class Slider(Mushroom):
    '''гриб Ползун'''
    coefficient_a : float = 0.5
    name : str = "slider"
    def __init__(self, display : Render = PyrayRenderImage, position : Vector2 = Vector2(40, 40)):
        '''
        конструктор
        Args:
            см. Mushroom.__init__()
        '''
        kwargs = {}
        kwargs["path"] = "textures/slider1.png"
        kwargs["max_hp"] = 1
        kwargs["speed"] = 1
        kwargs["name"] = "slider"
        kwargs["projectile_damage"] = 1
        kwargs["projectile_rate"] = 1
        kwargs["projectile_hit_probability"] = 0.5
        kwargs["pos"] = position
        kwargs["scale"] = 0.5
        #kwargs["pos"] = Vector2(31, 31)
        kwargs["display"] = display
        super().__init__(**kwargs)

class Longlegger(Mushroom):
    '''гриб Долгоножка'''
    coefficient_a : float = 0.6
    name : str = "longlegger"
    def __init__(self, display : Render = PyrayRenderImage, position : Vector2 = Vector2(40, 40)):
        '''
        конструктор
        Args:
            см. Mushroom.__init__()
        '''
        kwargs = {}
        kwargs["path"] = "textures/longlegger1.png"
        kwargs["max_hp"] = 12
        kwargs["speed"] = 7
        kwargs["name"] = "longlegger"
        kwargs["projectile_damage"] = 1
        kwargs["projectile_rate"] = 0.5
        kwargs["projectile_hit_probability"] = 0.6
        kwargs["pos"] = position
        kwargs["scale"] = 0.5
        #kwargs["pos"] = Vector2(31, 31)
        kwargs["display"] = display
        super().__init__(**kwargs)

class Walker(Mushroom):
    '''гриб Ходок'''
    coefficient_a : float = 0.4
    name : str = "walker"
    def __init__(self, display : Render = PyrayRenderImage, position : Vector2 = Vector2(40, 40)):
        '''
        конструктор
        Args:
            см. Mushroom.__init__()
        '''
        kwargs = {}
        kwargs["path"] = "textures/walker1.png"
        kwargs["max_hp"] = 7
        kwargs["speed"] = 4
        kwargs["name"] = "walker"
        kwargs["projectile_damage"] = 1
        kwargs["projectile_rate"] = 2
        kwargs["projectile_hit_probability"] = 0.8
        kwargs["pos"] = position
        #kwargs["pos"] = Vector2(31, 31)
        kwargs["display"] = display
        kwargs["scale"] = 0.5
        super().__init__(**kwargs)
