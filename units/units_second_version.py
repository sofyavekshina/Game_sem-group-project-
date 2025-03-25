import abc
from baselogic.objects import ImageObject
from mathematic import Vector2 # откуда модуль?
from math import sqrt
from random import random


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


class AbstractAttackingBehaviour(abc.ABC):  # вдруг понадобится, но вроде не нужен

    @abc.abstractmethod
    def attack(self, enemy: AbstractUnit):
        pass


class AbstractShootingBehaviour(abc.ABC):

    @abc.abstractmethod
    def shoot(self, aim: Vector2):
        pass
    

class AbstractMovingBehaviour(abc.ABC):
    
    @abc.abstractmethod
    def move(self, aim: Vector2):
        pass


class AbstractProducingBehaviour(abc.ABC):

    @abc.abstractmethod
    def replenish_recources(self, recources: dict[str, int]):
        pass

    @abc.abstractmethod
    def produce(self):
        pass

    @abc.abstractmethod
    def get_products(self):
        pass

    @abc.abstractmethod
    def take_products(self, products):
        pass


def try_get_key(d: dict, n: str):
    if n in d.keys():
        return d[n]
    return None

class Projectile(AbstractProjectile, ImageObject):
    
    def __init__(self, **kwargs):
        ImageObject.__init__(self, kwargs["path"], kwargs["pos"], kwargs["scale"], kwargs["z_index"], kwargs["collider"], kwargs["is_active"], kwargs["color"])
        self.__aim = try_get_key(kwargs,"aim")
        self.__distance = try_get_key(kwargs,"distance") or 0 # и остальные желательно так сделать
        self.__damage = try_get_key(kwargs,"damage") or 0
        self.__hit_probability = try_get_key(kwargs,"hit_probability") or 1
        self.__speed = try_get_key(kwargs,"speed") or 0

    def start(self):
        ImageObject.start(self)

    def update(self):

        if (self.__distance <= 0):
            self.end()

        x_distance = self.__aim.x - self.position.x
        y_distance = self.__aim.y - self.position.y
        distance = sqrt(x_distance ** 2 + y_distance ** 2)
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

    def __delete__(self): self.end()


class BaseUnit(AbstractUnit, ImageObject):
    def __init__(self, **kwargs):
        ImageObject.__init__(self, kwargs["path"], kwargs["pos"], kwargs["scale"], kwargs["z_index"], kwargs["collider"], kwargs["is_active"], kwargs["color"])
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
    

class MovingUnit(BaseUnit, AbstractMovingBehaviour):
    def __init__(self, **kwargs):
        BaseUnit.__init__(**kwargs)
        self._speed = kwargs["speed"]

    def move(self, aim: tuple[float, float]): # TODO: сюда pathfinding
        x_distance = aim.x - self.position.x
        y_distance = aim.y - self.position.y
        distance = sqrt(x_distance ** 2 + y_distance ** 2)
        delta_x = x_distance / distance * self._speed
        delta_y = y_distance / distance * self._speed
        self.position.x += delta_x
        self.position.y += delta_y


class AttackingUnit(BaseUnit, AbstractAttackingBehaviour): # вдруг понадобится, но вроде не нужен
    def __init__(self, **kwargs):
        BaseUnit.__init__(**kwargs)
        self._damage = kwargs["damage"]

    def attack(self, enemy: AbstractUnit):
        enemy.change_hp(-self._damage)


class ShootingUnit(BaseUnit, AbstractShootingBehaviour):
    def __init__(self, **kwargs):
        BaseUnit.__init__(**kwargs)
        
    def shoot(self, aim: Vector2):
        return {
            "name": self._name,
            "position": self.position,
            "aim": aim,
        }

        
class ProducingUnit(BaseUnit, AbstractProducingBehaviour):
    def __init__(self, **kwargs):
        BaseUnit.__init__(**kwargs)
        self._recources = kwargs["resources"]
        self._spending_recources = kwargs["producing_materials"]
        self._limits = kwargs["limits"]
        self._products = {}
        for i in self._spending_recources.keys():
            self._products[i] = 0

    def replenish_recources(self, recources):
        for i in recources.keys():
            self._recources[i] += recources[i]

    def produce(self):
        for i in self._spending_recources.keys():
            resource_checker = True

            for j in i.keys():
                if self._spending_recources[i][j] > self._recources[j]:
                    resource_checker = False
                    break

            if (resource_checker and (self._products[i] < self._limits[i])):
                self._products[i] += 1
                for j in i.keys():
                    self._recources[j] -= self._spending_recources[i][j]

    def get_products(self):
        return self._products
    
    def take_products(self, products):
        for i in products.keys():
            self._products[i] -= products[i]
            if (self._products[i] < 0):
                products[i] += self._products[i]
                self._products[i] = 0
        return products