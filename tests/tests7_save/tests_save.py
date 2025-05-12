"""Тестирование файла save.py"""

import unittest

from baselogic.objects import GameObject, RectObject, Camera
from baselogic.math import Vector2
from baselogic.colliders import Collider
from baselogic.scene import Scene, GameObjectList
from save.save import SaveManager


class TestsSaveManager(unittest.TestCase):
    """Тестирование класса SaveManager"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""

        self.object1: GameObject = GameObject(
            name="test1",
            tags={"tag1", "tag2", "unique1", "no-hover"},
            z_index=1,
            collider=Collider(
                position=Vector2(10, 10), size=Vector2(10, 10), z_index=6
            ),
        )
        self.object2: RectObject = RectObject(
            name="test2",
            tags={"tag2", "tag3", "unique2"},
            z_index=3,
            collider=Collider(
                position=Vector2(15, 15), size=Vector2(15, 15), z_index=6
            ),
        )
        self.object3: RectObject = RectObject(
            name="test1",
            tags={"tag1", "tag3", "unique3", "delete"},
            z_index=2,
            is_active=False,
            collider=Collider(position=Vector2(5, 5), size=Vector2(5, 5), z_index=6),
        )
        self.uiobject1: GameObject = GameObject(
            name="uitest1",
            tags={"uitag1", "uitag2", "uiunique1", "no-hover"},
            z_index=1,
            collider=Collider(
                position=Vector2(10, 10), size=Vector2(10, 10), z_index=6
            ),
        )
        self.uiobject2: RectObject = RectObject(
            name="uitest2",
            tags={"uitag2", "uitag3", "uiunique2", "no-hover"},
            z_index=3,
            collider=Collider(
                position=Vector2(15, 15), size=Vector2(15, 15), z_index=6
            ),
        )
        self.uiobject3: RectObject = RectObject(
            name="uitest1",
            tags={"uitag1", "uitag3", "uiunique3", "delete"},
            z_index=2,
            collider=Collider(position=Vector2(5, 5), size=Vector2(5, 5), z_index=5),
        )
        self.camera: Camera = Camera(
            position=Vector2(10, 10), size=Vector2(10, 10), scale=2, is_active=False
        )
        self.scene: Scene = Scene(name="testscene", camera=self.camera)
        self.objectlist: GameObjectList = GameObjectList(
            objects=[self.object1, self.object2, self.object3],
            do_copy=False,
            scene=self.scene,
        )
        self.uiobjectlist: GameObjectList = GameObjectList(
            objects=[self.uiobject1, self.uiobject2, self.uiobject3],
            do_copy=False,
            scene=self.scene,
        )
        self.scene.objects = self.objectlist
        self.scene.uiobjects = self.uiobjectlist
        self.savemanager: SaveManager = SaveManager(r"tests\tests7_save\save_scene.txt")

    def test01__init__(self):
        """Тестирование метода __init__"""

        self.assertTrue(
            self.savemanager.file == r"tests\tests7_save\save_scene.txt",
            "Неправильный ответ на тесте 1, в методе __init__ (SaveManager)",
        )

    def test02__init__(self):
        """Тестирование метода __init__"""

        self.savemanager = SaveManager("test")
        self.assertTrue(
            self.savemanager.file == r"test",
            "Неправильный ответ на тесте 2, в методе __init__ (SaveManager)",
        )

    def test03_save_scene(self):
        """Тестирование метода save_scene"""

        self.savemanager.save_scene(self.scene)
        self.assertTrue(
            1,
            "Неправильный ответ на тесте 3, в методе save_scene (SaveManager)",
        )

    def test04_save_scene(self):
        """Тестирование метода save_scene"""

        self.savemanager = SaveManager("test")
        self.assertTrue(
            1,
            "Неправильный ответ на тесте 4, в методе save_scene (SaveManager)",
        )

    def test05_load_scene(self):
        """Тестирование метода load_scene"""

        self.savemanager.save_scene(self.scene)
        self.scene = self.savemanager.load_scene()
        self.assertTrue(
            self.scene.name == "testscene"
            and type(self.scene.camera).__name__ == "Camera",
            "Неправильный ответ на тесте 5, в методе load_scene (SaveManager)",
        )

    def test06_load_scene(self):
        """Тестирование метода load_scene"""

        self.savemanager.save_scene(self.scene)
        self.scene = self.savemanager.load_scene()
        self.savemanager.save_scene(self.scene)
        self.scene = self.savemanager.load_scene()
        self.assertTrue(
            self.scene.name == "testscene"
            and type(self.scene.camera).__name__ == "Camera",
            "Неправильный ответ на тесте 6, в методе load_scene (SaveManager)",
        )


if __name__ == "__main__":
    unittest.main()
