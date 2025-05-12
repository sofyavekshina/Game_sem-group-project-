"""Тестирование файла tiles.py"""

import unittest

from tiles.tiles import Tile
from baselogic.render import PyrayRenderImagePro
from baselogic.math import Vector2
from baselogic.colliders import Collider


class TestTile(unittest.TestCase):
    """Тестирование класса Tile"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""

        self.object: Tile = Tile(
            passability=0.5,
            path="test",
            name="testtile",
            position=Vector2(10, 10),
            size=Vector2(10, 10),
            origin_position=Vector2(10, 10),
            origin_size=Vector2(10, 10),
            rotation=90,
            z_index=10,
            collider=Collider(Vector2(10, 10), Vector2(10, 10), z_index=10),
            display=PyrayRenderImagePro(),
            is_active=False,
            color=(0, 0, 0, 0),
            tags={"a", "b", "c"},
        )

    def test01__init__(self):
        """Тестирование метода __init__"""

        self.assertTrue(
            self.object.path == "test"
            and self.object.name == "testtile"
            and str(self.object.position) == "10.0 10.0"
            and str(self.object.size) == "10.0 10.0"
            and self.object.z_index == 10
            and self.object.rotation == 90
            and self.object._Tile__passability == 0.5
            and str(self.object.collider.position) == "10.0 10.0"
            and str(self.object.collider.size) == "10.0 10.0"
            and type(self.object.display).__name__ == "PyrayRenderImagePro"
            and self.object.is_active is False
            and self.object.color == (0, 0, 0, 0)
            and self.object.tags == {"a", "b", "c"}
            and str(self.object.absolute_collider.position) == "10.0 10.0"
            and str(self.object.absolute_collider.size) == "10.0 10.0"
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 377,
            "Неправильный ответ на тесте 1, в методе __init__ (Tile)",
        )

    def test02__init__(self):
        """Тестирование метода __init__"""

        self.object = Tile(passability=0.5, path="test")
        self.assertTrue(
            self.object.path == "test"
            and self.object.name == "image"
            and str(self.object.position) == "0.0 0.0"
            and str(self.object.size) == "0.0 0.0"
            and self.object.z_index == 0
            and self.object.rotation == 0
            and self.object._Tile__passability == 0.5
            and str(self.object.collider.position) == "0.0 0.0"
            and str(self.object.collider.size) == "1.0 1.0"
            and self.object.display.__name__ == "PyrayRenderImagePro"
            and self.object.is_active is True
            and self.object.color == (255, 255, 255, 255)
            and self.object.tags == set()
            and str(self.object.absolute_collider.position) == "0.0 0.0"
            and str(self.object.absolute_collider.size) == "1.0 1.0"
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 379,
            "Неправильный ответ на тесте 2, в методе __init__ (Tile)",
        )

    def test03_set_passability(self):
        """Тестирование метода set_passability"""

        self.object.set_passability(1)
        self.assertTrue(
            self.object._Tile__passability == 1,
            "Неправильный ответ на тесте 3, в методе set_passability (Tile)",
        )

    def test04_set_passability(self):
        """Тестирование метода set_passability"""

        self.object.set_passability(1)
        self.object.set_passability(0.5)
        self.assertTrue(
            self.object._Tile__passability == 0.5,
            "Неправильный ответ на тесте 4, в методе set_passability (Tile)",
        )

    def test05_get_passability(self):
        """Тестирование метода get_passability"""

        self.assertTrue(
            self.object.get_passability() == 0.5,
            "Неправильный ответ на тесте 5, в методе get_passability (Tile)",
        )

    def test06_get_passability(self):
        """Тестирование метода get_passability"""

        self.object.set_passability(1)
        self.assertTrue(
            self.object.get_passability() == 1,
            "Неправильный ответ на тесте 6, в методе get_passability (Tile)",
        )

    def test07_set_textures(self):
        """Тестирование метода set_textures"""

        self.object.set_textures("texture")
        self.assertTrue(
            self.object.path == "texture",
            "Неправильный ответ на тесте 7, в методе set_textures (Tile)",
        )

    def test08_set_textures(self):
        """Тестирование метода set_textures"""

        self.object.set_textures("texture")
        self.object.set_textures("test")
        self.assertTrue(
            self.object.path == "test",
            "Неправильный ответ на тесте 8, в методе set_textures (Tile)",
        )

    def test09_get_textures(self):
        """Тестирование метода get_textures"""

        self.assertTrue(
            self.object.get_textures() == "test",
            "Неправильный ответ на тесте 9, в методе get_textures (Tile)",
        )

    def test10_get_textures(self):
        """Тестирование метода get_textures"""

        self.object.set_textures("texture")
        self.assertTrue(
            self.object.get_textures() == "texture",
            "Неправильный ответ на тесте 10, в методе get_textures (Tile)",
        )


if __name__ == "__main__":
    unittest.main()
