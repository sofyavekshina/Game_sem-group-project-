'''Абстрактный юнит и action'ы'''
import abc
from copy import deepcopy
#from dataclasses import dataclass <- не используется
from math import sqrt
from random import random, randint
from datetime import datetime, timedelta
import pyray
from baselogic.objects import ImageObject
from baselogic.math import Vector2, Vector2Int, vector2_to_vector2int
from baselogic.scene import Scene, SceneManager, GameObjectList, GameObject
from baselogic.colliders import Collider
from items.items import AbstractItem
from units.action import AbstractAction
from baselogic.fps import FPSmanager
import g_field

class AbstractProjectile(abc.ABC):

    @abc.abstractmethod
    def __init__(self, **kwargs):
        pass

    @abc.abstractmethod
    def start(self):
        '''запуск'''

    @abc.abstractmethod
    def update(self, aim: Vector2):
        '''обновление'''

    @abc.abstractmethod
    def end(self):
        '''завершение'''

    @abc.abstractmethod
    def hit(self):
        pass


class AbstractUnit(abc.ABC):
    '''абстрактный юнит'''
    actions: list[AbstractAction]

    def __init__(self, pos: Vector2):
        self.position: Vector2 = pos

    def tick_actions(self, **kwargs):
        '''проверка action'ов каждый тик'''
        for i in self.actions:
            i.tick(self, kwargs)

    def run_actions(self, **kwargs):
        '''запуск action'ов'''
        for i in self.actions:
            i.action(self, kwargs)

#    @abc.abstractmethod
#    def __init__(self, **kwargs):   <- уже объявлен выше
#        pass

    @abc.abstractmethod
    def start(self):
        '''запуск'''

    @abc.abstractmethod
    def update(self):
        '''обновление'''

    @abc.abstractmethod
    def end(self):
        '''завершение'''

    @abc.abstractmethod
    def change_hp(self, delta_hp):
        '''изменение hp'''

    @abc.abstractmethod
    def get_hp(self):
        '''получение hp'''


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
        rate : int | float = 0,
        hit_probability : float = 1,
        precision : int | float = 0,
        path : str = "",
        z_index : int = 0,
        size : Vector2 = Vector2(0, 0),
        speed : int | float = 0,
        tags : set[str] = {},
        display = None
    ):
        """Инициализация

        Args:
            damage (int | float, optional): Урон за попадание снарядом. Defaults to 0.
            rate (int | float, optinal): Частота выпускания снарядов. Defaults to 0.
            hit_probability (float, optinal): коэффициент попадания. Defaults to 1.
            precision (int | float, optional): Разброс (в градусах). Defaults to 0.
            path (str, optional): Путь к текстуре. Defaults to "".
            z_index (int, optional): z_index. Defaults to 0.
            size (Vector2, optional): Размер снаряда (для коллайдера). Defaults to (0, 0).
            speed (int | float): Скорость снаряда. Defaults to 0.
            tags (set[str]) : тэги, нужные снарядам. Defaults to {"projectile"}.
            display: метод показа. Defaults to None
        """

        self.damage : int | float = damage
        self.rate : int | float = rate
        self.precision : int | float = precision
        self.path : str = path
        #print(self.path)
        self.z_index : int = z_index
        self.size : Vector2 = size
        self.speed : int | float = speed
        self.tags : set[str] = tags
        self.display = display
        self.hit_probability = hit_probability

    def shoot(self, position : Vector2,
                aim : Vector2, shoot_type : bool) -> None:
#         """Выстрел из оружия

#         Args:
#             position (Vector2): откуда стреляем
#             aim (Vector2): куда стреляем
#             shoot_type (bool): True - снаряд принадлежит "хорошему" юниту, False - "плохому"
#         """

        x_distance = aim.x - position.x
        y_distance = aim.y - position.y
        #print(x_distance, y_distance)
        distance = sqrt(x_distance**2 + y_distance**2)
        #print(self.path)
        new_projectile : Projectile = Projectile(
            path=self.path,
            name = "projectile",
            pos= position,
            scale= SceneManager().current_scene.camera.scale,
            z_index= self.z_index,
            collider= Collider( Vector2(0, 0),  Vector2(1, 1), self.z_index),
            is_active= True,
            color= None,
            aim=aim,
            distance=distance,
            damage=self.damage,
            hit_probability = self.hit_probability, # <-
            speed=self.speed,
            tags=self.tags,
            shoot_type=shoot_type,
            display = self.display
        )
        SceneManager().current_scene.objects.add(new_projectile, False)

#     def shoot_with_precision(self, position : Vector2,
#                              aim : Vector2, shoot_type : bool):
#         """Выстрел из оружия с разбросом

#         Args:
#             position (Vector2): откуда стреляем
#             aim (Vector2): куда стреляем
#             shoot_type (bool): True - снаряд принадлежит "хорошему" юниту, False - "плохому"
#         """

#         precision : int | float = randint(-self.precision / 2, self.precision / 2)
#         vector_aim : Vector2 = aim - position
#         vector_aim.rotate(precision)
#         aim = position + vector_aim
#         x_distance = aim.x - position.x
#         y_distance = aim.y - position.y
#         distance = sqrt(x_distance**2 + y_distance**2)
#         new_projectile : Projectile = Projectile(
#             path=self.path,
#             pos= position,
#             scale= SceneManager().current_scene.camera.scale,
#             z_index= self.z_index,
#             collider= Collider(position, self.size, self.z_index),
#             is_active= True,
#             color= None,
#             aim=aim,
#             distance=distance,
#             damage=self.damage,
#             hit_probability=0.8,
#             speed=self.speed,
#             tags=self.tags,
#             shoot_type=shoot_type
#         )
#         SceneManager().current_scene.objects.add(new_projectile)


class ShootingBehaviour(AbstractAction):
    '''Действие стреляния'''
    def __init__(self):
        self.weapons = list["AbstractWeapon"]
        self.last_shoot : dict[AbstractUnit : datetime] = {}

    def tick(self, unit: "AbstractAttackingUnit", **kwargs):
        if unit not in self.last_shoot:
            self.last_shoot[unit] = datetime.now()
        if self.last_shoot[unit] + timedelta(seconds = unit.get_weapon().rate) <= datetime.now():
            unit.get_weapon().shoot(kwargs["position"], kwargs["aim"], kwargs["shoot_type"])
            self.last_shoot[unit] = datetime.now()


class MovingBehaviour(AbstractAction):
    '''действие передвижения'''
    def __init__(self):
        self.moveto : dict[AbstractUnit : Vector2Int] = {}
        self.path : dict[AbstractUnit : list] = {}
        self.step_id : dict[AbstractUnit : int] = {}
        self.last_move : dict[AbstractUnit : datetime] = {}

    def action(self, unit: AbstractUnit, to: Vector2Int):
        if unit not in self.moveto:
            self.moveto[unit] = None
            self.path[unit] = None
            self.step_id[unit] = 0
            self.last_move[unit] = datetime.now()
        from moving.get import request
        self.moveto[unit] = to
        field = g_field.scene1.objects.get_first_by_name("field")
        self.path[unit] = request("path",
                                start = vector2_to_vector2int(unit.position / field.tile_size),
                                finish = self.moveto[unit],
                                field_size = field.field_size,
                                )
        self.step_id[unit] = 0
        if unit not in self.last_move:
            self.last_move[unit] = datetime.now()
        if self.path[unit][0] == -1:
            return "error"
        #print(self.path[unit][-1])
        return "ok"

    def tick(self, unit: AbstractUnit) -> str:
        from moving.get import request
        field = g_field.scene1.objects.get_first_by_name("field")
        #print(field.passability_changed)
        if field.passability_changed:
            field.passability_changed = False
            request("new", scene = g_field.scene1)
            return self.action(unit, self.moveto[unit])

        if self.step_id[unit] == len(self.path[unit]) - 1:
            return "finish"
        #print(self.last_move[unit] + timedelta(seconds = 5), datetime.now())
        if self.last_move[unit] + timedelta(seconds = 1 / unit.speed) <= datetime.now():
            self.step_id[unit] += 1
            new_coordinate = self.path[unit][self.step_id[unit]]
            unit.position = Vector2(new_coordinate.x, new_coordinate.y) * field.tile_size
            self.last_move[unit] = datetime.now()
        return "ok"

class AbstractAi(AbstractAction):
    '''абстрактный ИИ'''
    def __init__(self):
        self.mood : dict[AbstractUnit : str] = {}

    @abc.abstractmethod
    def action(self, unit: AbstractUnit):
        pass

    @abc.abstractmethod
    def tick(self, unit: AbstractUnit) -> None | str:
        pass

def check_passability_to(to : Vector2Int,
                        radius : int,
                        moving : MovingBehaviour,
                        unit : AbstractUnit) -> bool:
    '''проверка, что к этой клеточке можно подойти'''
    for x in range(-radius, radius + 1):
        for y in range(-radius, radius + 1):
            if moving.action(unit, to + Vector2Int(x, y)) != "error":
                return True
    return False

class MushroomAi(AbstractAi):
    '''ИИ для грибов'''
    # обратите внимание, сюда УЖЕ включен MovingBehaviour и ShootingBehaviour
    # поэтому в грибы их добавлять не нужно
    def __init__(self):
        super().__init__()
        self.attacked_unit : dict[AbstractUnit : AbstractUnit] = {}
        self.moving = MovingBehaviour()
        self.shooting = ShootingBehaviour()

    def action(self, unit: AbstractUnit):
        scene = g_field.scene1
        field = scene.objects.get_first_by_name("field")
        #print(unit.is_aggresive)
        if unit.is_aggresive:
            #print(type(self.attacked_unit[unit]))
            if not (self.attacked_unit[unit] is None or self.attacked_unit[unit].get_hp() <= 0):
                self.mood[unit] = "shooting"
                return
            attacked_units : GameObjectList = scene.objects.get_all_by_tag("can_capture")
            attacked_units.shuffle()
            try:    # Главное здание в приоритете
                u = scene.objects.get_first_by_name("mainbuilding")
                if check_passability_to(vector2_to_vector2int(u.position // field.tile_size), 1, self.moving, unit):
                    self.attacked_unit[unit] = u
                    #print(u.position)
                    self.mood[unit] = "walking"
                    #print("find", str(u.position))
                    return
            except:
                pass
            for u in attacked_units:
                if check_passability_to(vector2_to_vector2int(u.position // field.tile_size), 1, self.moving, unit):
                    self.attacked_unit[unit] = u
                    #print(u.position)
                    self.mood[unit] = "walking"
                    #print("find", str(u.position))
                    return
            unit.is_aggresive = False
        else:
            #if random() < 1 - (1 - 0.9999) ** (1 / (FPSmanager().get_fps() * 10)):
            #    self.mood[unit] = "standing"
            #else:
            #print("gg")
            from moving.get import request
            to = request("finish", start = vector2_to_vector2int(unit.position / field.tile_size), field_size = field.field_size)
            if to == -1:
                self.mood[unit] = "standing"
            else:
                if self.moving.action(unit, to) == "ok":
                    self.mood[unit] = "walking"


    def tick(self, unit: AbstractUnit) -> None | str:
        if unit not in self.mood:
            self.mood[unit] = "standing"
            self.attacked_unit[unit] = None
        #print(str(unit.position), self.mood[unit])
        if self.mood[unit] == "shooting":
            self.shooting.tick(unit, position = unit.position, aim = self.attacked_unit[unit].position, shoot_type = False)
            #print(self.attacked_unit[unit].get_hp())
            if self.attacked_unit[unit] is None or self.attacked_unit[unit].get_hp() <= 0:
                self.mood[unit] = "standing"
            #print(self.mood[unit])

        elif self.mood[unit] == "walking":
            result = self.moving.tick(unit)
            #print(result)
            if result == "finish":
                self.mood[unit] = "standing"
                #print("STOP")
            elif result == "error":
                self.mood[unit] = "standing"
            elif result == "ok":
                pass
            #print(self.mood[unit])

        elif self.mood[unit] == "standing":
            self.action(unit)


def dist(a: Vector2, b: Vector2):
    '''Рассчитать дистанцию'''
    return ((a.x - b.x) ** 2 + (a.y - b.y) ** 2) ** 0.5


# class ProducingBehaviour(AbstractAction):
#     '''действие изготовления'''
#     def __init__(
#         self, input_item_name: dict[str, int], result_item: AbstractItem, time=30
#     ):
#         """time - время на рецепт в секундах
#         result_item - прототип результатного предмета
#         input_item_name - соотношение названия предмета к нужному количеству"""
#         self.progress = 0
#         self.time = time
#         self.producing = False
#         self.item_requirements: dict[str, tuple[int, int]] = {
#             input_item_name[k]: (0, v) for k, v in input_item_name
#         }
#         self.result_item = deepcopy(result_item)

#     def tick(self, unit: AbstractUnit, **kwargs):
#         if not self.producing:
#             for i in self.item_requirements:
#                 if self.item_requirements[i][0] < self.item_requirements[i][1]:
#                     break
#             else:
#                 self.producing = True

#         if self.producing:
#             self.progress += pyray.get_frame_time()
#             if self.progress >= self.time:
#                 self.result_item.position = Vector2(
#                     self.result_item.position.x,
#                     unit.position.y - 2
#                 )
#                 SceneManager().current_scene.objects.add(self.result_item, do_copy=True)
#         else:
#             for i in filter(
#                 lambda x: dist(unit.position, x.position)
#                 and isinstance(x, AbstractItem)
#                 and x.name in self.item_requirements.keys,
#                 SceneManager().current_scene.objects,
#             ):
#                 self.item_requirements[i.name][0] += 1
#                 i.add_tag("to_delete")
#                 SceneManager().current_scene.objects.remove_all_by_tag("to_delete")


def try_get_key(d: dict, n: str):
    '''получить данные из словаря

    Args:
        d (dict): словарь
        n (str): ключ

    Returns:
        None | Any: если данный ключ присутсвует - возвращает содержимое
                    иначе - None
    '''
    if n in d.keys():
        return d[n]
    return None


class Projectile(AbstractProjectile, ImageObject):
    def __init__(self, **kwargs):
        #print(kwargs["path"])
        ImageObject.__init__(
            self,
            kwargs["path"],
            kwargs["name"],
            kwargs["pos"],
            kwargs["scale"],
            kwargs["z_index"],
            kwargs["collider"],
            kwargs["display"],
            kwargs["is_active"],
            kwargs["color"],
        )
        self.__aim = try_get_key(kwargs, "aim")
        #print(self.__aim)
        self.__distance = (
            try_get_key(kwargs, "distance") or 0
        )  # и остальные желательно так сделать
        #print(self.__distance)
        self.__damage = try_get_key(kwargs, "damage") or 0
        self.__hit_probability = try_get_key(kwargs, "hit_probability") or 1
        self.__speed = try_get_key(kwargs, "speed") or 0
        if try_get_key(kwargs, "shoot_type") or False:
            self.tags.add("good")
        else:
            self.tags.add("bad")
        for tag in try_get_key(kwargs, "shoot_type") or {}:
            self.tags.add(tag)
        #self.start()    # <- костыль
        self.last_time_error = None

    def start(self):
        ImageObject.start(self)

    def update(self):
        #print(self.__distance)
        if self.__distance <= 0:
            #print("gg")
            if self.last_time_error is None:
                #print("GG-if")
                self.last_time_error = datetime.now()
            elif self.last_time_error + timedelta(seconds = 1) <= datetime.now(): # <- очень очень большой костыль
                self.end()
                #print("GG-elif")
            return
        #print("jj")
        #print(self.__speed)
        x_distance = self.__aim.x - self.position.x
        y_distance = self.__aim.y - self.position.y
        distance = sqrt(x_distance**2 + y_distance**2)
        #print(x_distance**2, y_distance**2)
        delta_x = x_distance / distance * self.__speed
        delta_y = y_distance / distance * self.__speed
        self.position.x += delta_x
        self.position.y += delta_y
        self.__distance -= self.__speed
        ImageObject.update(self)
        self.collider.update_absolute_position()

    def end(self):
        self.tags.add("delete")
        ImageObject.end(self)

    def hit(self, enemy: AbstractUnit):
        if random() <= self.__hit_probability:
            #print("HIIIT")
            enemy.change_hp(-self.__damage)
        self.end()
        #print("hit")

    def __delete__(self):
        self.end()

    def on_collision_enter(self, gameobject : GameObject):
        #if gameobject.name != "projectile":
        #    print(gameobject.name)
        if "unit" not in gameobject.tags:
            return
        #print(gameobject.name, "good" in gameobject.tags, "bad" in self.tags)
        if ("bad" in gameobject.tags and
            "good" in self.tags or "good" in gameobject.tags and
            "bad" in self.tags):
            #print("hi")
            self.hit(gameobject)

class BaseUnit(AbstractUnit, ImageObject):
    '''базовый юнит'''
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
        if self._hp<=0: self.kill()

    def get_hp(self):
        return self._hp

    def kill(self):
        self.add_tag("delete")
        self.end()


# class MovingUnit(BaseUnit, AbstractMovingBehaviour):
#     def __init__(self, **kwargs):
#         BaseUnit.__init__(**kwargs)
#         self._speed = kwargs["speed"]

#     def move(self, aim: tuple[float, float]): # сюда pathfinding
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
