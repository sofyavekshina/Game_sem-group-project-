"""Тестирование файла objects.py"""

import unittest
import pyray
import copy

from baselogic.objects import (
    GameObject,
    RectObject,
    ImageObject,
    ProImageObject,
    TextObject,
    Camera,
)
from baselogic.colliders import Collider
from baselogic.math import Vector2
from baselogic.scene import GameObjectList
from managers.textures import TextureManager
from managers.fonts import FontManager


imageobject_textures = TextureManager()

textobject_fonts = FontManager()

class Test1GameObject(unittest.TestCase):
    """Тестирование класса Collider"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""
        self.object: GameObject = GameObject(
            name="test1",
            position=Vector2(10, 10),
            size=Vector2(10, 10),
            z_index=2,
            is_active=False,
            color=(0, 0, 0, 0),
            tags={"a", "b", "c"},
        )

    def test01_init(self):
        """Тестирование метода __init__"""
        self.object: GameObject = GameObject()
        self.assertTrue(
            self.object.name == "object"
            and str(self.object.position) == "0.0 0.0"
            and str(self.object.size) == "0.0 0.0"
            and self.object._z_index == 0
            and self.object.collider is None
            and self.object.display is None
            and self.object.is_active is True
            and self.object.color == (255, 255, 255, 255)
            and self.object.tags == set()
            and self.object._absolute_collider is None
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 4,
            "Неправильный ответ на тесте 1, в методе __init__ (GameObject)",
        )

    def test02_init(self):
        """Тестирование метода __init__"""
        self.assertTrue(
            self.object.name == "test1"
            and str(self.object.position) == "10.0 10.0"
            and str(self.object.size) == "10.0 10.0"
            and self.object._z_index == 2
            and self.object.collider is None
            and self.object.display is None
            and self.object.is_active is False
            and self.object.color == (0, 0, 0, 0)
            and self.object.tags == {"a", "b", "c"}
            and self.object._absolute_collider is None
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 5,
            "Неправильный ответ на тесте 2, в методе __init__ (GameObject)",
        )

    def test03_add_tag(self):
        """Тестирование метода add_tag"""
        self.object.add_tag("a")
        self.assertTrue(
            "a" in self.object.tags,
            "Неправильный ответ на тесте 3, в методе add_tag (GameObject)",
        )

    def test04_add_tag(self):
        """Тестирование метода add_tag"""
        self.object.add_tag("d")
        self.assertTrue(
            "d" in self.object.tags,
            "Неправильный ответ на тесте 4, в методе add_tag (GameObject)",
        )

    def test05_remove_tag(self):
        """Тестирование метода remove_tag"""
        self.object.remove_tag("a")
        self.assertFalse(
            "a" in self.object.tags,
            "Неправильный ответ на тесте 5, в методе remove_tag (GameObject)",
        )

    def test06_remove_tag(self):
        """Тестирование метода remove_tag"""
        self.object.remove_tag("d")
        self.assertFalse(
            "d" in self.object.tags,
            "Неправильный ответ на тесте 6, в методе remove_tag (GameObject)",
        )

    def test07_check_tag(self):
        """Тестирование метода check_tag"""
        self.assertTrue(
            self.object.check_tag("a"),
            "Неправильный ответ на тесте 7, в методе check_tag (GameObject)",
        )

    def test08_check_tag(self):
        """Тестирование метода check_tag"""
        self.assertFalse(
            self.object.check_tag("d"),
            "Неправильный ответ на тесте 8, в методе check_tag (GameObject)",
        )

    def test09_in_bound(self):
        """Тестирование метода in_bound"""
        test_vector: Vector2 = Vector2(15, 15)
        self.assertTrue(
            self.object.in_bound(test_vector),
            "Неправильный ответ на тесте 9, в методе in_bound (GameObject)",
        )

    def test10_in_bound(self):
        """Тестирование метода in_bound"""
        test_vector: Vector2 = Vector2(-1, -1)
        self.assertFalse(
            self.object.in_bound(test_vector),
            "Неправильный ответ на тесте 10, в методе in_bound (GameObject)",
        )

    def test11_in_bound(self):
        """Тестирование метода in_bound"""
        test_vector: Vector2 = Vector2(0, 5)
        self.assertFalse(
            self.object.in_bound(test_vector),
            "Неправильный ответ на тесте 11, в методе in_bound (GameObject)",
        )

    def test12_in_bound(self):
        """Тестирование метода in_bound"""
        test_vector: Vector2 = Vector2(10, 10)
        self.assertFalse(
            self.object.in_bound(test_vector),
            "Неправильный ответ на тесте 12, в методе in_bound (GameObject)",
        )

    def test13__deepcopy__(self):
        """Тестирование метода __deepcopy__"""
        newobject: GameObject = GameObject()
        self.object = copy.deepcopy(newobject)
        newobject.name = "test"
        self.assertTrue(
            self.object.id == 18 and self.object.name == "object",
            "Неправильный ответ на тесте 13, в методе __deepcopy__ (GameObject)",
        )

    def test14__deepcopy__(self):
        """Тестирование метода __deepcopy__"""
        newobject: GameObject = GameObject()
        self.object = copy.deepcopy(newobject)
        self.object.name = "test"
        self.assertTrue(
            self.object.id == 21 and newobject.name == "object",
            "Неправильный ответ на тесте 14, в методе __deepcopy__ (GameObject)",
        )

    def test15__getattr__(self):
        """Тестирование метода __getattr__"""
        self.assertTrue(
            self.object.name == "test1",
            "Неправильный ответ на тесте 15, в методе __getattr__ (GameObject)",
        )

    def test16__getattr__(self):
        """Тестирование метода __getattr__"""
        self.assertTrue(
            self.object.absolute_collider is None,
            "Неправильный ответ на тесте 16, в методе __getattr__ (GameObject)",
        )

    def test17__getattr__(self):
        """Тестирование метода __getattr__"""
        self.assertTrue(
            self.object.z_index == 2,
            "Неправильный ответ на тесте 17, в методе __getattr__ (GameObject)",
        )

    def test18__setattr__(self):
        """Тестирование метода __setattr__"""
        self.object.name = "test2"
        self.assertTrue(
            self.object.name == "test2",
            "Неправильный ответ на тесте 18, в методе __setattr__ (GameObject)",
        )

    def test19__setattr__(self):
        """Тестирование метода __setattr__"""
        self.object.FORCE_z_index = 3
        self.assertTrue(
            self.object._z_index == 3,
            "Неправильный ответ на тесте 19, в методе __setattr__ (GameObject)",
        )

    def test20__setattr__(self):
        """Тестирование метода __setattr__"""
        self.object.object_list = GameObjectList(objects=[self.object], do_copy=False)
        self.object.object_list_index = 0
        self.object.z_index = 3
        self.assertTrue(
            self.object.z_index == 3,
            "Неправильный ответ на тесте 20, в методе __setattr__ (GameObject)",
        )

    def test21__setattr__(self):
        """Тестирование метода __setattr__"""
        self.object.z_index = 3
        self.assertTrue(
            self.object.z_index == 3,
            "Неправильный ответ на тесте 21, в методе __setattr__ (GameObject)",
        )


class Test2RectObject(unittest.TestCase):
    """Тестирование класса RectObject"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""
        self.object: GameObject = RectObject(
            name="test1",
            position=Vector2(10, 10),
            size=Vector2(10, 10),
            z_index=2,
            collider=Collider(position=Vector2(10, 10), size=Vector2(10, 10)),
            is_active=False,
            color=(0, 0, 0, 0),
            tags={"a", "b", "c"},
        )

    def test1_init(self):
        """Тестирование метода __init__"""
        self.object: GameObject = RectObject()
        self.assertTrue(
            self.object.name == "rectangle"
            and str(self.object.position) == "0.0 0.0"
            and str(self.object.size) == "0.0 0.0"
            and self.object._z_index == 0
            and str(self.object.collider.position) == "0.0 0.0"
            and str(self.object.collider.size) == "1.0 1.0"
            and self.object.display.__name__ == "PyrayRenderRect"
            and self.object.is_active is True
            and self.object.color == (255, 255, 255, 255)
            and self.object.tags == set()
            and str(self.object._absolute_collider.position) == "0.0 0.0"
            and str(self.object._absolute_collider.size) == "1.0 1.0"
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 30,
            "Неправильный ответ на тесте 1, в методе __init__ (RectObject)",
        )

    def test2_init(self):
        """Тестирование метода __init__"""
        self.assertTrue(
            self.object.name == "test1"
            and str(self.object.position) == "10.0 10.0"
            and str(self.object.size) == "10.0 10.0"
            and self.object._z_index == 2
            and str(self.object.collider.position) == "10.0 10.0"
            and str(self.object.collider.size) == "10.0 10.0"
            and self.object.display.__name__ == "PyrayRenderRect"
            and self.object.is_active is False
            and self.object.color == (0, 0, 0, 0)
            and self.object.tags == {"a", "b", "c"}
            and str(self.object._absolute_collider.position) == "10.0 10.0"
            and str(self.object._absolute_collider.size) == "10.0 10.0"
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 31,
            "Неправильный ответ на тесте 2, в методе __init__ (RectObject)",
        )

    def test3_update(self):
        """Тестирование метода update"""
        self.object.update()
        self.assertTrue(
            str(self.object.absolute_collider.position) == "20.0 20.0"
            and str(self.object.absolute_collider.size) == "100.0 100.0",
            "Неправильный ответ на тесте 3, в методе update (RectObject)",
        )

    def test4_update(self):
        """Тестирование метода update"""
        self.object.collider = None
        self.object.update()
        self.assertTrue(
            str(self.object.absolute_collider.position) == "10.0 10.0"
            and str(self.object.absolute_collider.size) == "10.0 10.0",
            "Неправильный ответ на тесте 4, в методе update (RectObject)",
        )

    def test5_update(self):
        """Тестирование метода update"""
        self.object.collider = Collider()
        self.object.update()
        self.assertTrue(
            str(self.object.absolute_collider.position) == "10.0 10.0"
            and str(self.object.absolute_collider.size) == "0.0 0.0",
            "Неправильный ответ на тесте 5, в методе update (RectObject)",
        )


class Test3ImageObject(unittest.TestCase):
    """Тестирование класса ImageObject"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""
        pyray.set_trace_log_level(pyray.LOG_NONE)
        pyray.init_window(10, 10, "test window")
        self.object: GameObject = ImageObject(
            path=r"tests\apple.png",
            name="test1",
            position=Vector2(10, 10),
            size=Vector2(10, 10),
            scale=2.0,
            z_index=2,
            collider=Collider(position=Vector2(10, 10), size=Vector2(10, 10)),
            is_active=False,
            color=(0, 0, 0, 0),
            tags={"a", "b", "c"},
        )

    def tearDown(self):
        """Код, выполняемый после каждого теста"""
        pyray.close_window()

    def test1_init(self):
        """Тестирование метода __init__"""
        self.object: GameObject = ImageObject()
        self.assertTrue(
            self.object.path == ""
            and self.object.name == "image"
            and str(self.object.position) == "0.0 0.0"
            and str(self.object.size) == "0.0 0.0"
            and self.object.scale == 1
            and self.object._z_index == 0
            and str(self.object.collider.position) == "0.0 0.0"
            and str(self.object.collider.size) == "1.0 1.0"
            and self.object.display.__name__ == "PyrayRenderImage"
            and self.object.is_active is True
            and self.object.color == (255, 255, 255, 255)
            and self.object.tags == set()
            and str(self.object._absolute_collider.position) == "0.0 0.0"
            and str(self.object._absolute_collider.size) == "1.0 1.0"
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 36,
            "Неправильный ответ на тесте 1, в методе __init__ (ImageObject)",
        )

    def test2_init(self):
        """Тестирование метода __init__"""
        self.assertTrue(
            self.object.path == r"tests\apple.png"
            and self.object.name == "test1"
            and str(self.object.position) == "10.0 10.0"
            and str(self.object.size) == "10.0 10.0"
            and self.object.scale == 2
            and self.object._z_index == 2
            and str(self.object.collider.position) == "10.0 10.0"
            and str(self.object.collider.size) == "10.0 10.0"
            and self.object.display.__name__ == "PyrayRenderImage"
            and self.object.is_active is False
            and self.object.color == (0, 0, 0, 0)
            and self.object.tags == {"a", "b", "c"}
            and str(self.object._absolute_collider.position) == "10.0 10.0"
            and str(self.object._absolute_collider.size) == "10.0 10.0"
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 37,
            "Неправильный ответ на тесте 2, в методе __init__ (ImageObject)",
        )

    def test3_start(self):
        """Тестирование метода start"""
        self.object.start()
        self.assertTrue(
            imageobject_textures[r"tests\apple.png"],
            "Неправильный ответ на тесте 3, в методе start (ImageObject)",
        )

    def test4_start(self):
        """Тестирование метода start"""
        self.object.start()
        self.object.start()
        self.assertTrue(
            imageobject_textures[r"tests\apple.png"],
            "Неправильный ответ на тесте 4, в методе start (ImageObject)",
        )

    def test5_update(self):
        """Тестирование метода update"""
        self.object.start()
        self.object.scale = 10
        self.object.collider = None
        self.object.update()
        self.assertTrue(
            str(self.object.size) == "160 160"
            and str(self.object._absolute_collider.position) == "10.0 10.0"
            and str(self.object._absolute_collider.size) == "10.0 10.0",
            "Неправильный ответ на тесте 5, в методе update (ImageObject)",
        )

    def test6_update(self):
        """Тестирование метода update"""
        self.object.start()
        self.object.update()
        self.assertTrue(
            str(self.object.size) == "32.0 32.0"
            and str(self.object._absolute_collider.position) == "20.0 20.0"
            and str(self.object._absolute_collider.size) == "320.0 320.0",
            "Неправильный ответ на тесте 6, в методе update (ImageObject)",
        )


class Test4ProImageObject(unittest.TestCase):
    """Тестирование класса Vector2"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""
        pyray.set_trace_log_level(pyray.LOG_NONE)
        pyray.init_window(10, 10, "test window")
        self.object: GameObject = ProImageObject(
            path=r"tests\apple.png",
            name="test1",
            position=Vector2(10, 10),
            size=Vector2(10, 10),
            origin_position=Vector2(10, 10),
            origin_size=Vector2(10, 10),
            rotation=2.0,
            z_index=2,
            collider=Collider(position=Vector2(10, 10), size=Vector2(10, 10)),
            is_active=False,
            color=(0, 0, 0, 0),
            tags={"a", "b", "c"},
        )

    def tearDown(self):
        """Код, выполняемый после каждого теста"""
        pyray.close_window()

    def test1_init(self):
        """Тестирование метода __init__"""
        self.object: GameObject = ProImageObject()
        self.assertTrue(
            self.object.path == ""
            and self.object.name == "pro image"
            and str(self.object.position) == "0.0 0.0"
            and str(self.object.size) == "0.0 0.0"
            and str(self.object.origin_position) == "0.0 0.0"
            and str(self.object.origin_size) == "0.0 0.0"
            and self.object.rotation == 0
            and self.object._z_index == 0
            and str(self.object.collider.position) == "0.0 0.0"
            and str(self.object.collider.size) == "1.0 1.0"
            and self.object.display.__name__ == "PyrayRenderImagePro"
            and self.object.is_active is True
            and self.object.color == (255, 255, 255, 255)
            and self.object.tags == set()
            and str(self.object._absolute_collider.position) == "0.0 0.0"
            and str(self.object._absolute_collider.size) == "1.0 1.0"
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 43,
            "Неправильный ответ на тесте 1, в методе __init__ (ProImageObject)",
        )

    def test2_init(self):
        """Тестирование метода __init__"""
        self.assertTrue(
            self.object.path == r"tests\apple.png"
            and self.object.name == "test1"
            and str(self.object.position) == "10.0 10.0"
            and str(self.object.size) == "10.0 10.0"
            and str(self.object.origin_position) == "10.0 10.0"
            and str(self.object.origin_size) == "10.0 10.0"
            and self.object.rotation == 2
            and self.object._z_index == 2
            and str(self.object.collider.position) == "10.0 10.0"
            and str(self.object.collider.size) == "10.0 10.0"
            and self.object.display.__name__ == "PyrayRenderImagePro"
            and self.object.is_active is False
            and self.object.color == (0, 0, 0, 0)
            and self.object.tags == {"a", "b", "c"}
            and str(self.object._absolute_collider.position) == "10.0 10.0"
            and str(self.object._absolute_collider.size) == "10.0 10.0"
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 44,
            "Неправильный ответ на тесте 2, в методе __init__ (ProImageObject)",
        )

    def test3_start(self):
        """Тестирование метода start"""
        self.object.start()
        self.assertTrue(
            imageobject_textures[r"tests\apple.png"],
            "Неправильный ответ на тесте 3, в методе start (ProImageObject)",
        )

    def test4_start(self):
        """Тестирование метода start"""
        self.object.start()
        self.object.start()
        self.assertTrue(
            imageobject_textures[r"tests\apple.png"],
            "Неправильный ответ на тесте 4, в методе start (ProImageObject)",
        )

    def test5_update(self):
        """Тестирование метода update"""
        self.object.start()
        self.object.collider = None
        self.object.update()
        self.assertTrue(
            str(self.object._absolute_collider.position) == "10.0 10.0"
            and str(self.object._absolute_collider.size) == "10.0 10.0",
            "Неправильный ответ на тесте 5, в методе update (ProImageObject)",
        )

    def test6_update(self):
        """Тестирование метода update"""
        self.object.start()
        self.object.update()
        self.assertTrue(
            str(self.object._absolute_collider.position) == "20.0 20.0"
            and str(self.object._absolute_collider.size) == "100.0 100.0",
            "Неправильный ответ на тесте 6, в методе update (ProImageObject)",
        )


class Test5TextObject(unittest.TestCase):
    """Тестирование класса Vector2"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""
        pyray.set_trace_log_level(pyray.LOG_NONE)
        pyray.init_window(10, 10, "test window")
        self.object: GameObject = TextObject(
            font_path="tests\ascii.png",
            name="test1",
            text="Test1",
            font_size=16,
            spacing=5,
            position=Vector2(10, 10),
            size=Vector2(10, 10),
            z_index=2,
            collider=Collider(position=Vector2(10, 10), size=Vector2(10, 10)),
            is_active=False,
            color=(0, 0, 0, 0),
            tags={"a", "b", "c"},
        )

    def tearDown(self):
        """Код, выполняемый после каждого теста"""
        pyray.close_window()

    def test01_init(self):
        """Тестирование метода __init__"""
        self.object: GameObject = TextObject()
        self.assertTrue(
            self.object.path == ""
            and self.object.name == "text"
            and self.object.text == "Text"
            and self.object._font_size == 11
            and self.object.spacing == 0
            and str(self.object.position) == "0.0 0.0"
            and str(self.object.size) == "0.0 0.0"
            and self.object._z_index == 0
            and self.object.collider is None
            and self.object.display.__name__ == "PyrayRenderText"
            and self.object.is_active is True
            and self.object.color == (255, 255, 255, 255)
            and self.object.tags == set()
            and self.object._absolute_collider is None
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 50,
            "Неправильный ответ на тесте 1, в методе __init__ (TextObject)",
        )

    def test02_init(self):
        """Тестирование метода __init__"""
        self.assertTrue(
            self.object.path == "tests\ascii.png"
            and self.object.name == "test1"
            and self.object.text == "Test1"
            and self.object._font_size == 16
            and self.object.spacing == 5
            and str(self.object.position) == "10.0 10.0"
            and str(self.object.size) == "10.0 10.0"
            and self.object._z_index == 2
            and str(self.object.collider.position) == "10.0 10.0"
            and str(self.object.collider.size) == "10.0 10.0"
            and self.object.display.__name__ == "PyrayRenderText"
            and self.object.is_active is False
            and self.object.color == (0, 0, 0, 0)
            and self.object.tags == {"a", "b", "c"}
            and str(self.object._absolute_collider.position) == "10.0 10.0"
            and str(self.object._absolute_collider.size) == "10.0 10.0"
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 51,
            "Неправильный ответ на тесте 2, в методе __init__ (TextObject)",
        )

    def test03_load_font(self):
        """Тестирование метода load_font"""
        self.object.load_font(10)
        self.assertTrue(
            10 in textobject_fonts[self.object.path],
            "Неправильный ответ на тесте 3, в методе load_font (TextObject)",
        )

    def test04_load_font(self):
        """Тестирование метода load_font"""
        self.object.load_font(10)
        self.object.load_font(10)
        self.assertTrue(
            10 in textobject_fonts[self.object.path],
            "Неправильный ответ на тесте 4, в методе load_font (TextObject)",
        )

    def test05_start(self):
        """Тестирование метода start"""
        self.object = TextObject()
        self.object.start()
        self.assertTrue(
            11 in textobject_fonts[self.object.path],
            "Неправильный ответ на тесте 5, в методе start (TextObject)",
        )

    def test06_start(self):
        """Тестирование метода start"""
        self.object.start()
        self.assertTrue(
            16 in textobject_fonts[self.object.path],
            "Неправильный ответ на тесте 6, в методе start (TextObject)",
        )

    def test07_update(self):
        """Тестирование метода update"""
        self.object = TextObject()
        self.object.start()
        self.object.update()
        self.assertTrue(
            self.object._absolute_collider is None,
            "Неправильный ответ на тесте 7, в методе update (TextObject)",
        )

    def test08_update(self):
        """Тестирование метода update"""
        self.object.start()
        self.object.update()
        self.assertTrue(
            str(self.object._absolute_collider.position) == "20.0 20.0"
            and str(self.object._absolute_collider.size) == "100.0 100.0",
            "Неправильный ответ на тесте 8, в методе update (TextObject)",
        )

    def test09__getattr__(self):
        """Тестирование метода __getattr__"""
        self.assertTrue(
            self.object.name == "test1",
            "Неправильный ответ на тесте 9, в методе __getattr__ (TextObject)",
        )

    def test10__getattr__(self):
        """Тестирование метода __getattr__"""
        self.assertTrue(
            str(self.object._absolute_collider.position) == "10.0 10.0"
            and str(self.object._absolute_collider.size) == "10.0 10.0",
            "Неправильный ответ на тесте 10, в методе __getattr__ (TextObject)",
        )

    def test11__getattr__(self):
        """Тестирование метода __getattr__"""
        self.assertTrue(
            self.object.z_index == 2,
            "Неправильный ответ на тесте 11, в методе __getattr__ (TextObject)",
        )

    def test12__getattr__(self):
        """Тестирование метода __getattr__"""
        self.assertTrue(
            self.object.font_size == 16,
            "Неправильный ответ на тесте 12, в методе __getattr__ (TextObject)",
        )

    def test13__setattr__(self):
        """Тестирование метода __setattr__"""
        self.object.name = "test2"
        self.assertTrue(
            self.object.name == "test2",
            "Неправильный ответ на тесте 13, в методе __setattr__ (TextObject)",
        )

    def test14__setattr__(self):
        """Тестирование метода __setattr__"""
        self.object.FORCE_z_index = 3
        self.assertTrue(
            self.object._z_index == 3,
            "Неправильный ответ на тесте 14, в методе __setattr__ (TextObject)",
        )

    def test15__setattr__(self):
        """Тестирование метода __setattr__"""
        self.object.object_list = GameObjectList(objects=[self.object], do_copy=False)
        self.object.object_list_index = 0
        self.object.z_index = 3
        self.assertTrue(
            self.object.z_index == 3,
            "Неправильный ответ на тесте 15, в методе __setattr__ (GameObject)",
        )

    def test16__setattr__(self):
        """Тестирование метода __setattr__"""
        self.object.z_index = 3
        self.assertTrue(
            self.object.z_index == 3,
            "Неправильный ответ на тесте 16, в методе __setattr__ (GameObject)",
        )

    def test17__setattr__(self):
        """Тестирование метода __setattr__"""
        self.object.font_size = 3
        self.assertTrue(
            self.object.font_size == 3 and 3 in textobject_fonts[self.object.path],
            "Неправильный ответ на тесте 17, в методе __setattr__ (GameObject)",
        )


class Test6Camera(unittest.TestCase):
    """Тестирование класса Vector2"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""
        self.camera: Camera = Camera(
            position=Vector2(10, 10), size=Vector2(10, 10), scale=2, is_active=False
        )

    def test01_init(self):
        """Тестирование метода __init__"""
        self.camera: Camera = Camera()
        self.assertTrue(
            str(self.camera.position) == "0.0 0.0"
            and str(self.camera.size) == "0.0 0.0"
            and self.camera.scale == 1.0
            and self.camera.is_active is True,
            "Неправильный ответ на тесте 1, в методе __init__ (Camera)",
        )

    def test02_init(self):
        """Тестирование метода __init__"""
        self.assertTrue(
            str(self.camera.position) == "10.0 10.0"
            and str(self.camera.size) == "10.0 10.0"
            and self.camera.scale == 2
            and self.camera.is_active is False,
            "Неправильный ответ на тесте 2, в методе __init__ (Camera)",
        )

    def test03_check_object(self):
        """Тестирование метода check_object"""
        self.camera.scale = 1
        newobject: GameObject = GameObject(position=Vector2(15, 15), size=Vector2(1, 1))
        self.assertTrue(
            self.camera.check_object(newobject),
            "Неправильный ответ на тесте 3, в методе check_object (CameraObject)",
        )

    def test04_check_object(self):
        """Тестирование метода check_object"""
        self.camera.scale = 2
        newobject: GameObject = GameObject(position=Vector2(14, 14), size=Vector2(10, 10))
        self.assertTrue(
            self.camera.check_object(newobject),
            "Неправильный ответ на тесте 4, в методе check_object (CameraObject)",
        )

    def test05_check_object(self):
        """Тестирование метода check_object"""
        self.camera.scale = 2
        newobject: GameObject = GameObject(position=Vector2(15, 15), size=Vector2(10, 10))
        self.assertFalse(
            self.camera.check_object(newobject),
            "Неправильный ответ на тесте 5, в методе check_object (CameraObject)",
        )

    def test06_world_to_screen_point(self):
        """Тестирование метода world_to_screen_point"""
        self.camera.scale = 1
        vector: Vector2 = Vector2(15, 15)
        self.assertFalse(
            self.camera.world_to_screen_point(vector) == Vector2(5, 5),
            "Неправильный ответ на тесте 6, в методе world_to_screen_point (CameraObject)",
        )

    def test07_world_to_screen_point(self):
        """Тестирование метода world_to_screen_point"""
        self.camera.scale = 2
        vector: Vector2 = Vector2(12, 12)
        self.assertFalse(
            self.camera.world_to_screen_point(vector) == Vector2(4, 4),
            "Неправильный ответ на тесте 7, в методе world_to_screen_point (CameraObject)",
        )

    def test08_world_to_screen_point(self):
        """Тестирование метода world_to_screen_point"""
        self.camera.scale = 2
        vector: Vector2 = Vector2(10, 10)
        self.assertFalse(
            self.camera.world_to_screen_point(vector) == Vector2(0, 0),
            "Неправильный ответ на тесте 8, в методе world_to_screen_point (CameraObject)",
        )

    def test09_screen_to_world_point(self):
        """Тестирование метода screen_to_world_point"""
        self.camera.scale = 1
        vector: Vector2 = Vector2(5, 5)
        self.assertFalse(
            self.camera.screen_to_world_point(vector) == Vector2(15, 15),
            "Неправильный ответ на тесте 9, в методе screen_to_world_point (CameraObject)",
        )

    def test10_screen_to_world_point(self):
        """Тестирование метода screen_to_world_point"""
        self.camera.scale = 2
        vector: Vector2 = Vector2(4, 4)
        self.assertFalse(
            self.camera.screen_to_world_point(vector) == Vector2(12, 12),
            "Неправильный ответ на тесте 10, в методе screen_to_world_point (CameraObject)",
        )

    def test11_screen_to_world_point(self):
        """Тестирование метода screen_to_world_point"""
        self.camera.scale = 2
        vector: Vector2 = Vector2(0, 0)
        self.assertFalse(
            self.camera.screen_to_world_point(vector) == Vector2(10, 10),
            "Неправильный ответ на тесте 11, в методе screen_to_world_point (CameraObject)",
        )

    def test12_world_to_screen_size(self):
        """Тестирование метода world_to_screen_size"""
        self.camera.scale = 1
        vector: Vector2 = Vector2(5, 5)
        self.assertFalse(
            self.camera.world_to_screen_size(vector) == Vector2(5, 5),
            "Неправильный ответ на тесте 12, в методе world_to_screen_size (CameraObject)",
        )

    def test13_world_to_screen_size(self):
        """Тестирование метода world_to_screen_size"""
        self.camera.scale = 2
        vector: Vector2 = Vector2(2, 2)
        self.assertFalse(
            self.camera.world_to_screen_size(vector) == Vector2(4, 4),
            "Неправильный ответ на тесте 13, в методе world_to_screen_size (CameraObject)",
        )

    def test14_world_to_screen_size(self):
        """Тестирование метода world_to_screen_size"""
        self.camera.scale = 2
        vector: Vector2 = Vector2(0, 0)
        self.assertFalse(
            self.camera.world_to_screen_size(vector) == Vector2(0, 0),
            "Неправильный ответ на тесте 14, в методе world_to_screen_size (CameraObject)",
        )

    def test15_screen_to_world_size(self):
        """Тестирование метода screen_to_world_size"""
        self.camera.scale = 1
        vector: Vector2 = Vector2(5, 5)
        self.assertFalse(
            self.camera.screen_to_world_size(vector) == Vector2(5, 5),
            "Неправильный ответ на тесте 15, в методе screen_to_world_size (CameraObject)",
        )

    def test16_screen_to_world_size(self):
        """Тестирование метода screen_to_world_size"""
        self.camera.scale = 2
        vector: Vector2 = Vector2(4, 4)
        self.assertFalse(
            self.camera.screen_to_world_size(vector) == Vector2(2, 2),
            "Неправильный ответ на тесте 16, в методе screen_to_world_size (CameraObject)",
        )

    def test17_screen_to_world_size(self):
        """Тестирование метода screen_to_world_size"""
        self.camera.scale = 2
        vector: Vector2 = Vector2(0, 0)
        self.assertFalse(
            self.camera.screen_to_world_size(vector) == Vector2(0, 0),
            "Неправильный ответ на тесте 17, в методе screen_to_world_size (CameraObject)",
        )


if __name__ == "__main__":
    unittest.main()
