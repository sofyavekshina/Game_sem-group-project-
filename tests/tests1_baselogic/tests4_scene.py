"""Тестирование файла scene.py"""

import unittest

from unittest.mock import patch
from baselogic.math import Vector2
from baselogic.colliders import Collider
from baselogic.scene import GameObjectList, Scene, SceneManager
from baselogic.objects import GameObject, RectObject, Camera


class Test1GameObjectList(unittest.TestCase):
    """Тестирование класса Vector2"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""

        self.object1: GameObject = GameObject(
            name="test1",
            tags={"tag1", "tag2", "unique1"},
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
                position=Vector2(15, 15), size=Vector2(15, 15), z_index=10
            ),
        )
        self.object3: RectObject = RectObject(
            name="test1",
            tags={"tag1", "tag3", "unique3"},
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

    def test01_init(self):
        """Тестирование метода __init__"""

        self.objectlist: GameObjectList = GameObjectList()
        self.assertTrue(
            self.objectlist.objects == []
            and self.objectlist.z_index_sorted == []
            and self.objectlist.collider_sorted == []
            and self.objectlist.scene is None,
            "Неправильный ответ на тесте 1, в методе __init__ (GameObjectList)",
        )

    def test02_init(self):
        """Тестирование метода __init__"""

        self.assertTrue(
            [obj.id for obj in self.objectlist.objects] == [GameObject.id_counter - 3, GameObject.id_counter - 2, GameObject.id_counter - 1]
            and self.objectlist.z_index_sorted == [0, 2, 1]
            and self.objectlist.collider_sorted == [2, 0, 1]
            and self.objectlist.scene.name == "testscene",
            "Неправильный ответ на тесте 2, в методе __init__ (GameObjectList)",
        )

    def test03__binsearch_z_index(self):
        """Тестирование метода __binsearch_z_index"""

        self.assertTrue(
            self.objectlist._GameObjectList__binsearch_z_index(self.object1) == 1,
            "Неправильный ответ на тесте 3, в методе __binsearch_z_index (GameObjectList)",
        )

    def test04__binsearch_z_index(self):
        """Тестирование метода __binsearch_z_index"""

        self.assertTrue(
            self.objectlist._GameObjectList__binsearch_z_index(self.object2) == 3,
            "Неправильный ответ на тесте 4, в методе __binsearch_z_index (GameObjectList)",
        )

    def test05__binsearch_z_index(self):
        """Тестирование метода __binsearch_z_index"""

        self.assertTrue(
            self.objectlist._GameObjectList__binsearch_z_index(self.object3) == 2,
            "Неправильный ответ на тесте 5, в методе __binsearch_z_index (GameObjectList)",
        )

    def test06__binsearch_collider(self):
        """Тестирование метода __binsearch_collider"""

        self.assertTrue(
            self.objectlist._GameObjectList__binsearch_collider(self.object1) == 2,
            "Неправильный ответ на тесте 6, в методе __binsearch_collider (GameObjectList)",
        )

    def test07__binsearch_collider(self):
        """Тестирование метода __binsearch_collider"""

        self.assertTrue(
            self.objectlist._GameObjectList__binsearch_collider(self.object2) == 3,
            "Неправильный ответ на тесте 7, в методе __binsearch_collider (GameObjectList)",
        )

    def test08__binsearch_collider(self):
        """Тестирование метода __binsearch_collider"""

        self.assertTrue(
            self.objectlist._GameObjectList__binsearch_collider(self.object3) == 1,
            "Неправильный ответ на тесте 8, в методе __binsearch_collider (GameObjectList)",
        )

    def test09_add(self):
        """Тестирование метода add"""

        object: GameObject = GameObject(
            name="test1",
            tags={"tag1", "tag2", "unique4"},
            z_index=0,
            collider=Collider(
                position=Vector2(10, 10), size=Vector2(10, 10), z_index=9
            ),
        )
        self.objectlist.add(object)
        self.assertTrue(
            [obj.id for obj in self.objectlist.objects] == [GameObject.id_counter - 5, GameObject.id_counter - 4, GameObject.id_counter - 3, GameObject.id_counter - 1]
            and self.objectlist.z_index_sorted == [3, 0, 2, 1]
            and self.objectlist.collider_sorted == [2, 0, 3, 1],
            "Неправильный ответ на тесте 9, в методе add (GameObjectList)",
        )

    def test10_add(self):
        """Тестирование метода add"""

        object: GameObject = GameObject(
            name="test1",
            tags={"tag1", "tag2", "unique4"},
            z_index=5,
            collider=Collider(
                position=Vector2(20, 20), size=Vector2(20, 20), z_index=4
            ),
        )
        self.objectlist.add(object, do_copy=False)
        self.objectlist.scene = None
        self.assertTrue(
            [obj.id for obj in self.objectlist.objects] == [GameObject.id_counter - 4, GameObject.id_counter - 3, GameObject.id_counter - 2, GameObject.id_counter - 1]
            and self.objectlist.z_index_sorted == [0, 2, 1, 3]
            and self.objectlist.collider_sorted == [3, 2, 0, 1],
            "Неправильный ответ на тесте 10, в методе add (GameObjectList)",
        )

    def test11_get_by_id(self):
        """Тестирование метода get_by_id"""

        self.assertTrue(
            self.objectlist.get_by_id(GameObject.id_counter - 1).id == GameObject.id_counter - 1,
            "Неправильный ответ на тесте 11, в методе get_by_id (GameObjectList)",
        )

    def test12_get_by_id(self):
        """Тестирование метода get_by_id"""

        self.assertTrue(
            self.objectlist.get_by_id(-1) is None,
            "Неправильный ответ на тесте 12, в методе get_by_id (GameObjectList)",
        )

    def test13_get_first_by_name(self):
        """Тестирование метода get_first_by_name"""

        self.assertTrue(
            self.objectlist.get_first_by_name("test1").id == GameObject.id_counter - 3,
            "Неправильный ответ на тесте 13, в методе get_first_by_name (GameObjectList)",
        )

    def test14_get_first_by_name(self):
        """Тестирование метода get_first_by_name"""

        self.assertTrue(
            self.objectlist.get_first_by_name("test3") is None,
            "Неправильный ответ на тесте 14, в методе get_first_by_name (GameObjectList)",
        )

    def test15_get_all_by_name(self):
        """Тестирование метода get_all_by_name"""
        self.assertTrue(
            [obj.id for obj in self.objectlist.get_all_by_name("test1").objects]
            == [GameObject.id_counter - 3, GameObject.id_counter - 1],
            "Неправильный ответ на тесте 15, в методе get_all_by_name (GameObjectList)",
        )

    def test16_get_all_by_name(self):
        """Тестирование метода get_all_by_name"""

        self.assertTrue(
            self.objectlist.get_all_by_name("test3").objects == [],
            "Неправильный ответ на тесте 16, в методе get_all_by_name (GameObjectList)",
        )

    def test17_get_first_by_tag(self):
        """Тестирование метода get_first_by_tag"""

        self.assertTrue(
            self.objectlist.get_first_by_tag("tag1").id == GameObject.id_counter - 3,
            "Неправильный ответ на тесте 17, в методе get_first_by_tag (GameObjectList)",
        )

    def test18_get_first_by_tag(self):
        """Тестирование метода get_first_by_tag"""

        self.assertTrue(
            self.objectlist.get_first_by_tag("tag4") is None,
            "Неправильный ответ на тесте 18, в методе get_first_by_tag (GameObjectList)",
        )

    def test19_get_all_by_tag(self):
        """Тестирование метода get_all_by_tag"""

        self.assertTrue(
            [obj.id for obj in self.objectlist.get_all_by_tag("tag1").objects]
            == [GameObject.id_counter - 3, GameObject.id_counter - 1],
            "Неправильный ответ на тесте 19, в методе get_all_by_tag (GameObjectList)",
        )

    def test20_get_all_by_tag(self):
        """Тестирование метода get_all_by_tag"""

        self.assertTrue(
            [obj.id for obj in self.objectlist.get_all_by_tag("tag4").objects] == [],
            "Неправильный ответ на тесте 20, в методе get_all_by_tag (GameObjectList)",
        )

    def test21__remove_sorted(self):
        """Тестирование метода remove_sorted"""

        index_list: list[int] = [0, 1, 2, 3]
        self.objectlist._GameObjectList__remove_sorted(2, index_list)
        self.assertTrue(
            index_list == [0, 1, 2],
            "Неправильный ответ на тесте 21, в методе __remove_sorted (GameObjectList)",
        )

    def test22__remove_sorted(self):
        """Тестирование метода remove_sorted"""

        index_list: list[int] = [0, 1, 2, 3]
        self.objectlist._GameObjectList__remove_sorted(2, index_list, False)
        self.assertTrue(
            index_list == [0, 1, 3],
            "Неправильный ответ на тесте 22, в методе __remove_sorted (GameObjectList)",
        )

    def test23_remove_by_id(self):
        """Тестирование метода remove_by_id"""

        self.objectlist.remove_by_id(GameObject.id_counter - 1)
        self.assertTrue(
            [obj.id for obj in self.objectlist.objects] == [GameObject.id_counter - 3, GameObject.id_counter - 2],
            "Неправильный ответ на тесте 23, в методе remove_by_id (GameObjectList)",
        )

    def test24_remove_by_id(self):
        """Тестирование метода remove_by_id"""

        self.objectlist.remove_by_id(-1)
        self.assertTrue(
            [obj.id for obj in self.objectlist.objects] == [GameObject.id_counter - 3, GameObject.id_counter - 2, GameObject.id_counter - 1],
            "Неправильный ответ на тесте 24, в методе remove_by_id (GameObjectList)",
        )

    def test25_remove_first_by_name(self):
        """Тестирование метода remove_first_by_name"""

        self.objectlist.remove_first_by_name("test1")
        self.assertTrue(
            [obj.name for obj in self.objectlist.objects] == ["test2", "test1"],
            "Неправильный ответ на тесте 25, в методе remove_first_by_name (GameObjectList)",
        )

    def test26_remove_first_by_name(self):
        """Тестирование метода remove_first_by_name"""

        self.objectlist.remove_first_by_name("test4")
        self.assertTrue(
            [obj.name for obj in self.objectlist.objects]
            == ["test1", "test2", "test1"],
            "Неправильный ответ на тесте 26, в методе remove_first_by_name (GameObjectList)",
        )

    def test27_remove_all_by_name(self):
        """Тестирование метода remove_all_by_name"""

        self.objectlist.remove_all_by_name("test1")
        self.assertTrue(
            [obj.name for obj in self.objectlist.objects] == ["test2"],
            "Неправильный ответ на тесте 27, в методе remove_all_by_name (GameObjectList)",
        )

    def test28_remove_all_by_name(self):
        """Тестирование метода remove_all_by_name"""

        self.objectlist.remove_all_by_name("test4")
        self.assertTrue(
            [obj.name for obj in self.objectlist.objects]
            == ["test1", "test2", "test1"],
            "Неправильный ответ на тесте 28, в методе remove_all_by_name (GameObjectList)",
        )

    def test29_remove_first_by_tag(self):
        """Тестирование метода remove_first_by_tag"""

        self.objectlist.remove_first_by_tag("tag1")
        self.assertTrue(
            [obj.name for obj in self.objectlist.objects] == ["test2", "test1"],
            "Неправильный ответ на тесте 29, в методе remove_first_by_tag (GameObjectList)",
        )

    def test30_remove_first_by_tag(self):
        """Тестирование метода remove_first_by_tag"""

        self.objectlist.remove_first_by_tag("tag4")
        self.assertTrue(
            [obj.name for obj in self.objectlist.objects]
            == ["test1", "test2", "test1"],
            "Неправильный ответ на тесте 30, в методе remove_first_by_tag (GameObjectList)",
        )

    def test31_remove_all_by_tag(self):
        """Тестирование метода remove_all_by_tag"""

        self.objectlist.remove_all_by_tag("tag1")
        self.assertTrue(
            [obj.name for obj in self.objectlist.objects] == ["test2"],
            "Неправильный ответ на тесте 31, в методе remove_all_by_tag (GameObjectList)",
        )

    def test32_remove_all_by_tag(self):
        """Тестирование метода remove_all_by_tag"""

        self.objectlist.remove_all_by_tag("tag4")
        self.assertTrue(
            [obj.name for obj in self.objectlist.objects]
            == ["test1", "test2", "test1"],
            "Неправильный ответ на тесте 32, в методе remove_all_by_tag (GameObjectList)",
        )

    def test33_change_z_index(self):
        """Тестирование метода change_z_index"""

        self.objectlist.change_z_index(1, 0)
        self.assertTrue(
            self.objectlist.z_index_sorted == [1, 0, 2],
            "Неправильный ответ на тесте 33, в методе change_z_index (GameObjectList)",
        )

    def test34_change_z_index(self):
        """Тестирование метода change_z_index"""

        self.objectlist.change_z_index(1, 3)
        self.assertTrue(
            self.objectlist.z_index_sorted == [0, 2, 1],
            "Неправильный ответ на тесте 34, в методе change_z_index (GameObjectList)",
        )

    def test35_change_collider_z_index(self):
        """Тестирование метода change_collider_z_index"""

        self.objectlist.change_collider_z_index(1, 4)
        self.assertTrue(
            self.objectlist.collider_sorted == [1, 2, 0],
            "Неправильный ответ на тесте 35, в методе change_collider_z_index (GameObjectList)",
        )

    def test36_change_collider_z_index(self):
        """Тестирование метода change_collider_z_index"""

        self.objectlist.change_collider_z_index(1, 20)
        self.assertTrue(
            self.objectlist.collider_sorted == [2, 0, 1],
            "Неправильный ответ на тесте 36, в методе change_collider_z_index (GameObjectList)",
        )

    def test37___getitem__(self):
        """Тестирование метода __getitem__"""

        self.assertTrue(
            self.objectlist[0].id == GameObject.id_counter - 3,
            "Неправильный ответ на тесте 37, в методе __getitem__ (GameObjectList)",
        )

    def test38___getitem__(self):
        """Тестирование метода __getitem__"""

        self.assertTrue(
            self.objectlist[-1].id == GameObject.id_counter - 1,
            "Неправильный ответ на тесте 38, в методе __getitem__ (GameObjectList)",
        )

    def test39___len__(self):
        """Тестирование метода __len__"""

        self.assertTrue(
            len(self.objectlist) == 3,
            "Неправильный ответ на тесте 39, в методе __len__ (GameObjectList)",
        )

    def test40___len__(self):
        """Тестирование метода __len__"""

        self.objectlist = GameObjectList()
        self.assertTrue(
            len(self.objectlist) == 0,
            "Неправильный ответ на тесте 40, в методе __len__ (GameObjectList)",
        )


class Test2Scene(unittest.TestCase):
    """Тестирование класса Scene"""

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

    def test01__init__(self):
        """Тестирование метода __init__"""

        self.scene = Scene()
        self.assertTrue(
            self.scene.name == "scene"
            and type(self.scene.camera).__name__ == "Camera"
            and type(self.scene.objects).__name__ == "GameObjectList"
            and type(self.scene.uiobjects).__name__ == "GameObjectList",
            "Неправильный ответ на тесте 1, в методе __init__ (Scene)",
        )

    def test02__init__(self):
        """Тестирование метода __init__"""

        self.assertTrue(
            self.scene.name == "testscene"
            and type(self.scene.camera).__name__ == "Camera"
            and type(self.scene.objects).__name__ == "GameObjectList"
            and type(self.scene.uiobjects).__name__ == "GameObjectList",
            "Неправильный ответ на тесте 2, в методе __init__ (Scene)",
        )

    def test03_start(self):
        """Тестирование метода start"""

        self.scene = Scene()
        self.assertTrue(
            not False in [obj.awakened for obj in self.scene.objects.objects]
            and not False in [obj.awakened for obj in self.scene.uiobjects.objects],
            "Неправильный ответ на тесте 3, в методе start (Scene)",
        )

    def test04_start(self):
        """Тестирование метода start"""

        self.scene.start()
        self.assertTrue(
            not False in [obj.awakened for obj in self.scene.objects.objects]
            and not False in [obj.awakened for obj in self.scene.uiobjects.objects],
            "Неправильный ответ на тесте 4, в методе start (Scene)",
        )

    def test05_collision(self):
        """Тестирование метода collision"""

        self.scene.collision(
            self.scene.objects.objects[0], self.scene.objects.objects[1]
        )
        self.assertFalse(
            self.scene.objects.objects[1].id in self.scene.objects.objects[0].collizions,
            "Неправильный ответ на тесте 5, в методе collision (Scene)",
        )

    def test06_collision(self):
        """Тестирование метода collision"""

        try:
            self.scene.objects.objects[0].collizions.add(GameObject.id_counter - 1)
            self.scene.collision(
                self.scene.objects.objects[0], self.scene.objects.objects[1]
            )
        except Exception as e:
            self.fail("Неправильный ответ на тесте 6, в методе collision (Scene)")

    def test07_collision(self):
        """Тестирование метода collision"""

        self.scene.objects.objects[0].collizions.add(GameObject.id_counter - 1)
        self.scene.collision(
            self.scene.objects.objects[0], self.scene.objects.objects[2]
        )
        self.assertTrue(
            GameObject.id_counter - 1 in self.scene.objects.objects[0].collizions,
            "Неправильный ответ на тесте 7, в методе collision (Scene)",
        )

    @patch("pyray.get_mouse_position")
    def test08_update(self, mock_get_mouse_position):
        """Тестирование метода update"""

        mock_get_mouse_position.return_value = Vector2(5, 5)
        self.scene.objects.objects[0].collizions.add(GameObject.id_counter - 4)
        self.scene.update()
        self.assertTrue(
            [obj.id for obj in self.scene.objects.objects] == [GameObject.id_counter - 6, GameObject.id_counter - 5]
            and [obj.id for obj in self.scene.uiobjects.objects] == [GameObject.id_counter - 3, GameObject.id_counter - 2],
            "Неправильный ответ на тесте 8, в методе update (Scene)",
        )

    @patch("pyray.get_mouse_position")
    def test09_update(self, mock_get_mouse_position):
        """Тестирование метода update"""

        mock_get_mouse_position.return_value = Vector2(15, 15)
        self.scene.update()
        self.assertTrue(
            [obj.id for obj in self.scene.objects.objects] == [GameObject.id_counter - 6, GameObject.id_counter - 5]
            and [obj.id for obj in self.scene.uiobjects.objects] == [GameObject.id_counter - 3, GameObject.id_counter - 2],
            "Неправильный ответ на тесте 9, в методе update (Scene)",
        )


class Test3SceneManager(unittest.TestCase):
    """Тестирование класса SceneManager"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""

        self.scene1: Scene = Scene(name="scene1")
        self.scene2: Scene = Scene(name="scene2")
        self.scene3: Scene = Scene(name="scene3")
        self.scene_manager: SceneManager = SceneManager()
        self.scene_manager.scenes = [self.scene1, self.scene2, self.scene3]

    def test1__init__(self):
        """Тестирование метода __init__"""

        self.scene_manager = SceneManager()
        self.assertTrue(
            [scene.name for scene in self.scene_manager.scenes]
            == ["scene1", "scene2", "scene3"],
            "Неправильный ответ на тесте 1, в методе __init__ (SceneManager)",
        )

    def test2__init__(self):
        """Тестирование метода __init__"""

        self.assertTrue(
            [scene.name for scene in self.scene_manager.scenes]
            == ["scene1", "scene2", "scene3"],
            "Неправильный ответ на тесте 2, в методе __init__ (SceneManager)",
        )

    def test3_add_scene(self):
        """Тестирование метода add_scene"""

        self.scene_manager.add_scene(Scene())
        self.assertTrue(
            [scene.name for scene in self.scene_manager.scenes]
            == ["scene1", "scene2", "scene3", "scene"],
            "Неправильный ответ на тесте 3, в методе add_scene (SceneManager)",
        )

    def test4_add_scene(self):
        """Тестирование метода add_scene"""

        self.scene_manager.add_scene(Scene(name="scene3"))
        self.assertTrue(
            [scene.name for scene in self.scene_manager.scenes]
            == ["scene1", "scene2", "scene3", "scene3"],
            "Неправильный ответ на тесте 4, в методе add_scene (SceneManager)",
        )

    def test5_remove_scene(self):
        """Тестирование метода remove_scene"""

        self.scene_manager.remove_scene("scene1")
        self.assertTrue(
            [scene.name for scene in self.scene_manager.scenes] == ["scene2", "scene3"],
            "Неправильный ответ на тесте 5, в методе remove_scene (SceneManager)",
        )

    def test6_remove_scene(self):
        """Тестирование метода remove_scene"""

        with self.assertRaises(
            ValueError,
            msg="Неправильный ответ на тесте 6, в методе remove_scene (SceneManager)",
        ):
            self.scene_manager.remove_scene("scene")

    def test7_change_scene(self):
        """Тестирование метода change_scene"""

        self.scene_manager.change_scene("scene1")
        self.assertTrue(
            self.scene_manager.current_scene.name == "scene1",
            "Неправильный ответ на тесте 7, в методе change_scene (SceneManager)",
        )

    def test8_change_scene(self):
        """Тестирование метода change_scene"""

        with self.assertRaises(
            ValueError,
            msg="Неправильный ответ на тесте 8, в методе change_scene (SceneManager)",
        ):
            self.scene_manager.change_scene("scene")


if __name__ == "__main__":
    unittest.main()
