"""Тестирование файла items.py"""

import unittest

from items.items import AbstractItem
from baselogic.objects import GameObject
from baselogic.math import Vector2
from baselogic.colliders import Collider


class TestAbstractIteme(unittest.TestCase):
    """Тестирование класса AbstractIteme"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""

        self.object: GameObject

    def test1__init__(self):
        """Тестирование метода __init__"""

        self.object = AbstractItem(
            mass=100,
            path=r"tests\tests1_baselogic\apple.png",
            name="test1",
            position=Vector2(0, 0),
            scale=2.0,
            z_index=2,
            collider=Collider(position=Vector2(0, 0), size=Vector2(0, 0), z_index=0),
            is_active=True,
            color=(255, 255, 255, 255),
        )
        self.assertTrue(
            self.object.path == r"tests\tests1_baselogic\apple.png"
            and self.object.name == "test1"
            and str(self.object.position) == "0.0 0.0"
            and str(self.object.size) == "0.0 0.0"
            and self.object.scale == 2
            and self.object.z_index == 2
            and str(self.object.collider.position) == "0.0 0.0"
            and str(self.object.collider.size) == "0.0 0.0"
            and self.object.display.__name__ == "PyrayRenderImage"
            and self.object.is_active is True
            and self.object.color == (255, 255, 255, 255)
            and self.object.tags == set()
            and str(self.object.absolute_collider.position) == "0.0 0.0"
            and str(self.object.absolute_collider.size) == "0.0 0.0"
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 375,
            "Неправильный ответ на тесте 1, в методе __init__ (AbstractIteme)",
        )

    def test2__init__(self):
        """Тестирование метода __init__"""

        self.object: GameObject = AbstractItem(
            mass=50,
            path=r"tests\tests1_baselogic\apple.png",
            name="test2",
            position=Vector2(10, 10),
            scale=2.0,
            z_index=2,
            collider=Collider(position=Vector2(10, 10), size=Vector2(10, 10)),
            is_active=False,
            color=(0, 0, 0, 0),
        )
        self.assertTrue(
            self.object.path == r"tests\tests1_baselogic\apple.png"
            and self.object.name == "test2"
            and str(self.object.position) == "10.0 10.0"
            and str(self.object.size) == "0.0 0.0"
            and self.object.scale == 2
            and self.object.z_index == 2
            and str(self.object.collider.position) == "10.0 10.0"
            and str(self.object.collider.size) == "10.0 10.0"
            and self.object.display.__name__ == "PyrayRenderImage"
            and self.object.is_active is False
            and self.object.color == (0, 0, 0, 0)
            and self.object.tags == set()
            and str(self.object.absolute_collider.position) == "10.0 10.0"
            and str(self.object.absolute_collider.size) == "10.0 10.0"
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 376,
            "Неправильный ответ на тесте 2, в методе __init__ (AbstractIteme)",
        )


if __name__ == "__main__":
    unittest.main()
