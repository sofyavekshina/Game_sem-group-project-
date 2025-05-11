import abc
from copy import deepcopy
from dataclasses import dataclass

import pyray
from baselogic.objects import ImageObject
from baselogic.math import Vector2
from baselogic.scene import *
from baselogic.colliders import Collider
from math import sqrt
from random import random, randint
from units.action import AbstractAction
from items.items import AbstractItem


class AbstractProjectile(abc.ABC):

    @abc.abstractmethod
    def __init__(self, **kwargs):
        pass

    @abc.abstractmethod
    def start(self):
        pass

    @abc.abstractmethod
    def update(self, aim: Vector2):
        pass

    @abc.abstractmethod
    def end(self):
        pass

    @abc.abstractmethod
    def hit(self):
        pass


class AbstractUnit(abc.ABC):
    actions: list[AbstractAction]

    def __init__(self, pos: Vector2):
        self.position: Vector2 = pos

    def tick_actions(self, **kwargs):
        for i in self.actions:
            i.tick(self, kwargs)

    def run_actions(self, **kwargs):
        for i in self.actions:
            i.action(self, kwargs)

    @abc.abstractmethod
    def __init__(self, **kwargs):
        pass

    @abc.abstractmethod
    def start(self):
        pass

    @abc.abstractmethod
    def update(self):
        pass

    @abc.abstractmethod
    def end(self):
        pass

    @abc.abstractmethod
    def change_hp(self, delta_hp):
        pass

    @abc.abstractmethod
    def get_hp(self):
        pass


# class AbstractAttackingBehaviour(AbstractAction):  # вдруг понадобится, но вроде не нужен

#     @abc.abstractmethod
#     def attack(self, enemy: AbstractUnit):
#         pass


class AbstractWeapon(abc.ABC):
    """Абстрактный класс оружия"""
    @abc.abstractmethod
    def __init__(self):
        """Инициализация"""

    @abc.abstractmethod
    def shoot(self, position : Vector2, aim : Vector2, shoot_type : bool):
        """Выстрел из оружия

        Args:
            position (Vector2): откуда стреляем
            aim (Vector2): куда стреляем
            shoot_type (bool): True - снаряд принадлежит "хорошему" юниту, False - "плохому"
        """


class BaseWeapon(AbstractWeapon):
    """Базовый класс оружия"""
    def __init__(self,
        damage : int | float = 0,
        precision : int | float = 0,
        path : str = "",
        z_index : int = 0,
        size : Vector2 = Vector2(0, 0),
        speed : int | float = 0,
        tags : set[str] = {}
    ):
        """Инициализация

        Args:
            damage (int | float, optional): Урон за попадание снарядом. Defaults to 0.
            precision (int | float, optional): Разброс (в градусах). Defaults to 0.
            path (str, optional): Путь к текстуре. Defaults to "".
            z_index (int, optional): z_index. Defaults to 0.
            size (Vector2, optional): Размер снаряда (для коллайдера). Defaults to (0, 0).
            speed (int | float): Скорость снаряда. Defaults to 0.
            tags (set[str]) : тэги, нужные снарядам. Defaults to {"projectile"}.
        """

        self.damage : int | float = damage
        self.precision : int | float = precision
        self.path : str = path
        self.z_index : int = z_index
        self.size : Vector2 = size
        self.speed : int | float = speed
        self.tags : set[str] = tags

    def shoot(self, position : Vector2,
              aim : Vector2, shoot_type : bool) -> None:
        """Выстрел из оружия

        Args:
            position (Vector2): откуда стреляем
            aim (Vector2): куда стреляем
            shoot_type (bool): True - снаряд принадлежит "хорошему" юниту, False - "плохому"
        """

        x_distance = aim.x - position.x
        y_distance = aim.y - position.y
        distance = sqrt(x_distance**2 + y_distance**2)
        new_projectile : Projectile = Projectile(
            path=self.path,
            pos= position,
            scale= SceneManager().current_scene.camera.scale,
            z_index= self.z_index,
            collider= Collider(position, self.size, self.z_index),
            is_active= True,
            color= (255, 255, 255, 255),
            aim=aim,
            distance=distance,
            damage=self.damage,
            hit_probability=0.8,
            speed=self.speed,
            tags=self.tags,
            shoot_type=shoot_type
        )
        SceneManager().current_scene.objects.add(new_projectile)

    def shoot_with_precision(self, position : Vector2,
                             aim : Vector2, shoot_type : bool):
        """Выстрел из оружия с разбросом

        Args:
            position (Vector2): откуда стреляем
            aim (Vector2): куда стреляем
            shoot_type (bool): True - снаряд принадлежит "хорошему" юниту, False - "плохому"
        """

        precision : int | float = randint(-self.precision / 2, self.precision / 2)
        vector_aim : Vector2 = aim - position
        vector_aim.rotate(precision)
        aim = position + vector_aim
        x_distance = aim.x - position.x
        y_distance = aim.y - position.y
        distance = sqrt(x_distance**2 + y_distance**2)
        new_projectile : Projectile = Projectile(
            path=self.path,
            pos= position,
            scale= SceneManager().current_scene.camera.scale,
            z_index= self.z_index,
            collider= Collider(position, self.size, self.z_index),
            is_active= True,
            color= (255, 255, 255, 255),
            aim=aim,
            distance=distance,
            damage=self.damage,
            hit_probability=0.8,
            speed=self.speed,
            tags=self.tags,
            shoot_type=shoot_type
        )
        SceneManager().current_scene.objects.add(new_projectile)


class ShootingBehaviour(AbstractAction):
    def __init__(self):
        self.weapons = list["AbstractWeapon"]

    def tick(self, unit: AbstractUnit):
        pass  # ждать до AbstractWeapon


class MovingBehaviour(AbstractAction):
    def __init__(self):
        self.moveto = Vector2()

    def action(self, unit: AbstractUnit, to: Vector2):
        self.moveto = to

    def tick(self, unit: AbstractUnit):
        """сюда паффайндинг"""


def dist(a: Vector2, b: Vector2):
    return ((a.x - b.x) ** 2 + (a.y - b.y) ** 2) ** 0.5


class ProducingBehaviour(AbstractAction):
    def __init__(
        self, input_item_name: dict[str, int], result_item: AbstractItem, time=30
    ):
        """time - время на рецепт в секундах
        result_item - прототип результатного предмета
        input_item_name - соотношение названия предмета к нужному количеству"""
        self.progress = 0
        self.time = time
        self.producing = False
        self.item_requirements: dict[str, tuple[int, int]] = {
            input_item_name[k]: (0, v) for k, v in input_item_name
        }
        self.result_item = deepcopy(result_item)

    def tick(self, unit: AbstractUnit, **kwargs):
        if not self.producing:
            for i in self.item_requirements:
                if self.item_requirements[i][0] < self.item_requirements[i][1]:
                    break
            else:
                self.producing = True

        if self.producing:
            self.progress += pyray.get_frame_time()
            if self.progress >= self.time:
                self.result_item.position.y = unit.position.y - 2
                SceneManager().current_scene.objects.add(self.result_item, do_copy=True)
        else:
            for i in filter(
                lambda x: dist(unit.position, x.position)
                and isinstance(x, AbstractItem)
                and x.name in self.item_requirements.keys,
                SceneManager().current_scene.objects,
            ):
                self.item_requirements[i.name][0] += 1
                i.add_tag("to_delete")
                SceneManager().current_scene.objects.remove_all_by_tag("to_delete")


def try_get_key(d: dict, n: str):
    if n in d.keys():
        return d[n]
    return None


class Projectile(AbstractProjectile, ImageObject):

    def __init__(self, **kwargs):
        ImageObject.__init__(
            self,
            kwargs["path"],
            kwargs["pos"],
            kwargs["scale"],
            kwargs["z_index"],
            kwargs["collider"],
            kwargs["is_active"],
            kwargs["color"],
        )
        self.__aim = try_get_key(kwargs, "aim")
        self.__distance = (
            try_get_key(kwargs, "distance") or 0
        )  # и остальные желательно так сделать
        self.__damage = try_get_key(kwargs, "damage") or 0
        self.__hit_probability = try_get_key(kwargs, "hit_probability") or 1
        self.__speed = try_get_key(kwargs, "speed") or 0
        if try_get_key(kwargs, "shoot_type") or False:
            self.tags.add("good")
        else:
            self.tags.add("bad")
        for tag in try_get_key(kwargs, "shoot_type") or {}:
            self.tags.add(tag)

    def start(self):
        ImageObject.start(self)

    def update(self):

        if self.__distance <= 0:
            self.end()

        x_distance = self.__aim.x - self.position.x
        y_distance = self.__aim.y - self.position.y
        distance = sqrt(x_distance**2 + y_distance**2)
        delta_x = x_distance / distance * self.__speed
        delta_y = y_distance / distance * self.__speed
        self.position.x += delta_x
        self.position.y += delta_y
        self.__distance -= self.__speed

    def end(self):
        ImageObject.end()

    def hit(self, enemy: AbstractUnit):
        if random() <= self.__hit_probability:
            enemy.change_hp(-self.__damage)
        self.end()

    def __delete__(self):
        self.end()

    def on_collision_enter(self, gameobject : GameObject):
        if "unit" not in gameobject.tags:
            return

        if "bad" in gameobject.tags and "good" in self.tags or "good" in gameobject.tags and "bad" in self.tags:
            self.hit(gameobject)



class BaseUnit(AbstractUnit, ImageObject):
    def __init__(self, **kwargs):
        ImageObject.__init__(
            self,
            kwargs["path"],
            kwargs["pos"],
            kwargs["scale"],
            kwargs["z_index"],
            kwargs["collider"],
            kwargs["is_active"],
            kwargs["color"],
        )
        self._hp = kwargs["hp"]
        self._name = kwargs["name"]

    def start(self):
        ImageObject.start(self)

    def update(self):
        pass

    def end(self):
        ImageObject.end()

    def change_hp(self, delta_hp):
        self._hp += delta_hp

    def get_hp(self):
        return self._hp


# class MovingUnit(BaseUnit, AbstractMovingBehaviour):
#     def __init__(self, **kwargs):
#         BaseUnit.__init__(**kwargs)
#         self._speed = kwargs["speed"]

#     def move(self, aim: tuple[float, float]): # TODO: сюда pathfinding
#         x_distance = aim.x - self.position.x
#         y_distance = aim.y - self.position.y
#         distance = sqrt(x_distance ** 2 + y_distance ** 2)
#         delta_x = x_distance / distance * self._speed
#         delta_y = y_distance / distance * self._speed
#         self.position.x += delta_x
#         self.position.y += delta_y


# class AttackingUnit(BaseUnit, AbstractAttackingBehaviour): # вдруг понадобится, но вроде не нужен
#     def __init__(self, **kwargs):
#         BaseUnit.__init__(**kwargs)
#         self._damage = kwargs["damage"]

#     def attack(self, enemy: AbstractUnit):
#         enemy.change_hp(-self._damage)


# class ShootingUnit(BaseUnit, AbstractShootingBehaviour):
#     def __init__(self, **kwargs):
#         BaseUnit.__init__(**kwargs)

#     def shoot(self, aim: Vector2):
#         return {
#             "name": self._name,
#             "position": self.position,
#             "aim": aim,
#         }


# class ProducingUnit(BaseUnit, AbstractProducingBehaviour):
# def __init__(self, **kwargs):
#     BaseUnit.__init__(**kwargs)
#     self._recources = kwargs["resources"]
#     self._spending_recources = kwargs["producing_materials"]
#     self._limits = kwargs["limits"]
#     self._products = {}
#     for i in self._spending_recources.keys():
#         self._products[i] = 0

# def replenish_recources(self, recources):
#     for i in recources.keys():
#         self._recources[i] += recources[i]

# def produce(self):
#     for i in self._spending_recources.keys():
#         resource_checker = True

#         for j in i.keys():
#             if self._spending_recources[i][j] > self._recources[j]:
#                 resource_checker = False
#                 break

#         if (resource_checker and (self._products[i] < self._limits[i])):
#             self._products[i] += 1
#             for j in i.keys():
#                 self._recources[j] -= self._spending_recources[i][j]

# def get_products(self):
#     return self._products

# def take_products(self, products):
#     for i in products.keys():
#         self._products[i] -= products[i]
#         if (self._products[i] < 0):
#             products[i] += self._products[i]
#             self._products[i] = 0
#     return products
