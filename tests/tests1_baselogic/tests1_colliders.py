"""Тестирование файла colliders.py"""

import unittest
import copy

from baselogic.colliders import Collider, check_collision, check_collision_force
from baselogic.objects import GameObject
from baselogic.scene import GameObjectList
from baselogic.math import Vector2


class Test1Collider(unittest.TestCase):
    """Тестирование класса Collider"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""

        self.collider: Collider

    def test1__init__(self):
        """Тестирование метода __init__"""

        self.collider: Collider = Collider()
        self.assertTrue(
            (self.collider.position.x, self.collider.position.y) == (0, 0)
            and (self.collider.size.x, self.collider.size.y) == (1, 1)
            and self.collider.z_index == 0
            and self.collider.gameobject is None
            and self.collider.no_copy == ["gameobject"],
            "Неправильный ответ на тесте 1, в методе __init__ (Collider)",
        )

    def test2__init__(self):
        """Тестирование метода __init__"""

        gameobject: GameObject = GameObject()
        self.collider: Collider = Collider(
            Vector2(10, 10), Vector2(5, 5), 1, gameobject
        )
        self.assertTrue(
            (self.collider.position.x, self.collider.position.y) == (10, 10)
            and (self.collider.size.x, self.collider.size.y) == (5, 5)
            and self.collider.z_index == 1
            and self.collider.gameobject.id == GameObject.id_counter - 1
            and self.collider.no_copy == ["gameobject"],
            "Неправильный ответ на тесте 2, в методе __init__ (Collider)",
        )

    def test3__deepopy__(self):
        """Тестирование метода __deepcopy__"""

        collider1: Collider = Collider()
        self.collider: Collider = copy.deepcopy(collider1)
        self.assertTrue(
            (self.collider.position.x, self.collider.position.y) == (0, 0)
            and (self.collider.size.x, self.collider.size.y) == (1, 1)
            and self.collider.z_index == 0
            and self.collider.gameobject is None
            and self.collider.no_copy == ["gameobject"],
            "Неправильный ответ на тесте 3, в методе __deepcopy__ (Collider)",
        )

    def test4__deepopy__(self):
        """Тестирование метода __deepcopy__"""

        gameobject: GameObject = GameObject()
        collider2: Collider = Collider(Vector2(10, 10), Vector2(5, 5), 1, gameobject)
        self.collider: Collider = copy.deepcopy(collider2)
        collider2.position = Vector2(11, 11)
        self.assertTrue(
            (self.collider.position.x, self.collider.position.y) == (10, 10)
            and (self.collider.size.x, self.collider.size.y) == (5, 5)
            and self.collider.z_index == 1
            and self.collider.gameobject is None
            and self.collider.no_copy == ["gameobject"],
            "Неправильный ответ на тесте 4, в методе __deepcopy__ (Collider)",
        )

    def test5_getattr__(self):
        """Тестирование метода __getattr__"""

        self.collider: Collider = Collider()
        self.assertTrue(
            self.collider.z_index == 0,
            "Неправильный ответ на тесте 5, в методе __getattr__ (Collider)",
        )

    def test6_getattr__(self):
        """Тестирование метода __getattr__"""

        self.collider: Collider = Collider()
        self.assertTrue(
            (self.collider.position.x, self.collider.position.y) == (0, 0),
            "Неправильный ответ на тесте 6, в методе __getattr__ (Collider)",
        )

    def test7_setattr__(self):
        """Тестирование метода __setattr__"""

        self.collider: Collider = Collider()
        self.collider.position = Vector2(1, 1)
        self.assertTrue(
            (self.collider.position.x, self.collider.position.y) == (1, 1),
            "Неправильный ответ на тесте 7, в методе __setattr__ (Collider)",
        )

    def test8_setattr__(self):
        """Тестирование метода __setattr__"""

        self.collider: Collider = Collider()
        self.collider.z_index = 1
        self.assertTrue(
            self.collider.z_index == 1,
            "Неправильный ответ на тесте 8, в методе __setattr__ (Collider)",
        )

    def test9_setattr__(self):
        """Тестирование метода __setattr__"""

        gameobject: GameObject = GameObject()
        gameobjectlist: GameObjectList = GameObjectList(
            objects=[gameobject], do_copy=False
        )
        self.collider: Collider = Collider(
            Vector2(10, 10), Vector2(5, 5), 1, gameobject
        )
        gameobject.object_list = gameobjectlist
        gameobject.object_list_index = 0
        gameobject.collider = self.collider
        self.collider.z_index = 1
        self.assertTrue(
            self.collider.z_index == 1,
            "Неправильный ответ на тесте 9, в методе __setattr__ (Collider)",
        )


class Test2CheckCollisionObjectsForce(unittest.TestCase):
    """Тестирование функции check_collision_force"""

    def test1_check_collision_force(self):
        """Тестирование функции check_collision_force"""

        object1: None = None
        object2: None = None
        self.assertFalse(
            check_collision_force(object1, object2),
            "Неправильный ответ на тесте 1, в функции check_collision_force",
        )

    def test2_check_collision_force(self):
        """Тестирование функции check_collision_force"""

        object1: Collider = Collider()
        object1.absolute_position = Vector2(10, 10)
        object1.absolute_size = Vector2(10, 10)
        object2: Collider = Collider()
        object2.absolute_position = Vector2(5, 5)
        object2.absolute_size = Vector2(10, 10)
        self.assertTrue(
            check_collision_force(object1, object2),
            "Неправильный ответ на тесте 2, в функции check_collision_force",
        )

    def test3_check_collision_force(self):
        """Тестирование функции check_collision_force"""

        object1: Collider = Collider(position=Vector2(10, 10), size=Vector2(10, 10))
        object2: Collider = Collider(position=Vector2(0, 0), size=Vector2(5, 5))
        self.assertFalse(
            check_collision_force(object1, object2),
            "Неправильный ответ на тесте 3, в функции check_collision_force",
        )


class Test3CheckCollisionObjects(unittest.TestCase):
    """Тестирование функции check_collision"""

    def test1_check_collision(self):
        """Тестирование функции check_collision"""

        object1: None = None
        object2: None = None
        self.assertFalse(
            check_collision(object1, object2),
            "Неправильный ответ на тесте 1, в функции check_collision",
        )

    def test2_check_collision(self):
        """Тестирование функции check_collision"""

        object1: Collider = Collider()
        object1.absolute_position = Vector2(10, 10)
        object1.absolute_size = Vector2(10, 10)
        object2: Collider = Collider()
        object2.absolute_position = Vector2(5, 5)
        object2.absolute_size = Vector2(10, 10)
        self.assertTrue(
            check_collision(object1, object2),
            "Неправильный ответ на тесте 2, в функции check_collision",
        )

    def test3_check_collision(self):
        """Тестирование функции check_collision"""

        object1: Collider = Collider(position=Vector2(10, 10), size=Vector2(10, 10))
        object2: Collider = Collider(
            position=Vector2(5, 5), size=Vector2(10, 10), z_index=1
        )
        self.assertFalse(
            check_collision(object1, object2),
            "Неправильный ответ на тесте 3, в функции check_collision",
        )

    def test4_check_collision(self):
        """Тестирование функции check_collision"""

        object1: Collider = Collider(position=Vector2(10, 10), size=Vector2(10, 10))
        object2: Collider = Collider(position=Vector2(0, 0), size=Vector2(5, 5))
        self.assertFalse(
            check_collision(object1, object2),
            "Неправильный ответ на тесте 4, в функции check_collision",
        )

    def test5_check_collision(self):
        """Тестирование функции check_collision"""

        object1: Collider = Collider(position=Vector2(10, 10), size=Vector2(10, 10))
        object2: Collider = Collider(
            position=Vector2(0, 0), size=Vector2(5, 5), z_index=1
        )
        self.assertFalse(
            check_collision(object1, object2),
            "Неправильный ответ на тесте 5, в функции check_collision",
        )


if __name__ == "__main__":
    unittest.main()
