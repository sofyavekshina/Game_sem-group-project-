"""Тестирование файла field.py"""

import unittest

from unittest.mock import patch
from baselogic.objects import GameObject, RectObject, Camera
from baselogic.colliders import Collider
from baselogic.scene import GameObjectList, Scene, SceneManager
from baselogic.render import PyrayRenderRect
from baselogic.math import Vector2
from field.field import SelectionFrame, Field


scene_manager = SceneManager()
scene_manager.current_scene = Scene()


class Test1SelectionFrame(unittest.TestCase):
    """Тестирование класса SelectionFrame"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""

        self.object1: GameObject = GameObject(
            name="test1",
            tags={"tag1", "tag2", "unique1", "selected"},
            z_index=1,
            collider=Collider(
                position=Vector2(10, 10), size=Vector2(10, 10), z_index=6
            ),
        )
        self.object2: RectObject = RectObject(
            name="test2",
            tags={"tag2", "tag3", "unique2", "selected"},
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
        self.field: GameObject = Field()
        self.field.selected_units = self.objectlist
        self.object: GameObject = SelectionFrame(
            name="test",
            position=Vector2(10, 10),
            size=Vector2(10, 10),
            z_index=10,
            collider=Collider(Vector2(10, 10), Vector2(10, 10), 5),
            display=PyrayRenderRect,
            is_active=True,
            color=(10, 10, 10, 10),
            tags={"a", "b", "c"},
        )
        self.object.field = self.field
        self.object.camera = self.camera
        self.object.start_position = Vector2(10, 10)

    def test01_init(self):
        """Тестирование метода __init__"""

        self.object: GameObject = SelectionFrame()
        self.assertTrue(
            self.object.name == "selection frame"
            and str(self.object.position) == "0.0 0.0"
            and str(self.object.size) == "0.0 0.0"
            and self.object.z_index == 9
            and str(self.object.collider.position) == "0.0 0.0"
            and str(self.object.collider.size) == "1.0 1.0"
            and self.object.collider.z_index == 0
            and self.object.display.__name__ == "PyrayRenderRect"
            and self.object.is_active is True
            and self.object.color == (40, 60, 180, 100)
            and self.object.tags == {"no-hover", "selection-frame"}
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == GameObject.id_counter - 1,
            "Неправильный ответ на тесте 1, в методе __init__ (SelectionFrame)",
        )

    def test02_init(self):
        """Тестирование метода __init__"""

        self.assertTrue(
            self.object.name == "test"
            and str(self.object.position) == "10.0 10.0"
            and str(self.object.size) == "10.0 10.0"
            and self.object.z_index == 10
            and str(self.object.collider.position) == "10.0 10.0"
            and str(self.object.collider.size) == "10.0 10.0"
            and self.object.collider.z_index == 5
            and self.object.display.__name__ == "PyrayRenderRect"
            and self.object.is_active is True
            and self.object.color == (10, 10, 10, 10)
            and self.object.tags == {"a", "b", "c", "no-hover", "selection-frame"}
            and self.object.collizions == set()
            and self.object.awakened is False
            and self.object.object_list is None
            and self.object.object_list_index is None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == GameObject.id_counter - 1,
            "Неправильный ответ на тесте 2, в методе __init__ (SelectionFrame)",
        )

    def test03_start_selection(self):
        """Тестирование метода start_selection"""

        position: Vector2 = Vector2(5, 5)
        self.object.start_selection(position, self.field)
        self.assertTrue(
            "selected" not in self.object1.tags
            and "selected" not in self.object2.tags
            and "selected" not in self.object3.tags
            and [obj.id for obj in self.field.selected_units.objects] == []
            and str(self.object.start_position) == "5.0 5.0"
            and self.object.is_active,
            "Неправильный ответ на тесте 1, в методе start_selection (SelectionFrame)",
        )

    def test04_start_selection(self):
        """Тестирование метода start_selection"""

        position: Vector2 = Vector2(0, 0)
        self.object.start_selection(position, self.field)
        self.assertTrue(
            "selected" not in self.object1.tags
            and "selected" not in self.object2.tags
            and "selected" not in self.object3.tags
            and [obj.id for obj in self.field.selected_units.objects] == []
            and str(self.object.start_position) == "0.0 0.0"
            and self.object.is_active,
            "Неправильный ответ на тесте 4, в методе start_selection (SelectionFrame)",
        )

    def test05_end_selection(self):
        """Тестирование метода end_selection"""

        self.object.is_active = True
        self.object.collizions.add(1)
        self.object1.collizions.add(self.object.id)
        self.object2.collizions.add(self.object.id)
        self.object3.collizions.add(self.object.id)
        self.object.end_selection()
        self.assertTrue(
            self.object.id not in self.object1.collizions
            and self.object.id not in self.object2.collizions
            and self.object.id not in self.object3.collizions
            and not self.object.is_active
            and self.object.collizions == set(),
            "Неправильный ответ на тесте 5, в методе end_selection (SelectionFrame)",
        )

    def test06_end_selection(self):
        """Тестирование метода end_selection"""

        self.object1.collizions.add(self.object.id)
        self.object2.collizions.add(self.object.id)
        self.object3.collizions.add(self.object.id)
        self.object.end_selection()
        self.assertTrue(
            self.object.id not in self.object1.collizions
            and self.object.id not in self.object2.collizions
            and self.object.id not in self.object3.collizions
            and not self.object.is_active
            and self.object.collizions == set(),
            "Неправильный ответ на тесте 6, в методе end_selection (SelectionFrame)",
        )

    @patch("pyray.get_mouse_position")
    def test07_update(self, mock_get_mouse_position):
        """Тестирование метода update"""

        mock_get_mouse_position.return_value = Vector2(15, 15)
        self.object.update()
        self.assertTrue(
            str(self.object.size) == "0.0 0.0"
            and str(self.object.position) == "10.0 10.0",
            "Неправильный ответ на тесте 7, в методе update (SelectionFrame)",
        )

    @patch("pyray.get_mouse_position")
    def test08_update(self, mock_get_mouse_position):
        """Тестирование метода update"""

        mock_get_mouse_position.return_value = Vector2(5, 5)
        self.object.update()
        self.assertTrue(
            str(self.object.size) == "0.0 0.0"
            and str(self.object.position) == "10.0 10.0",
            "Неправильный ответ на тесте 8, в методе update (SelectionFrame)",
        )

    def test09_on_collision_enter(self):
        """Тестирование метода on_collision_enter"""

        newobject: GameObject = GameObject()
        newobject.add_tag("unit", "movable")
        self.object.on_collision_enter(newobject)
        self.assertFalse(
            newobject.check_tag("selected")
            and newobject.id in [obj.id for obj in self.object.field.selected_units],
            "Неправильный ответ на тесте 9, в методе on_collision_enter (SelectionFrame)",
        )

    def test10_on_collision_enter(self):
        """Тестирование метода on_collision_enter"""

        newobject: GameObject = GameObject()
        self.object.on_collision_enter(newobject)
        self.assertTrue(
            not newobject.check_tag("selected")
            and not newobject.id
            in [obj.id for obj in self.object.field.selected_units],
            "Неправильный ответ на тесте 10, в методе on_collision_enter (SelectionFrame)",
        )

    def test09_on_collision_exit(self):
        """Тестирование метода on_collision_exit"""

        newobject: GameObject = GameObject()
        newobject.add_tag("unit", "movable", "selected")
        self.object.on_collision_exit(newobject)
        self.assertTrue(
            not newobject.check_tag("selected")
            and not newobject.id
            in [obj.id for obj in self.object.field.selected_units],
            "Неправильный ответ на тесте 9, в методе on_collision_exit (SelectionFrame)",
        )

    def test10_on_collision_exit(self):
        """Тестирование метода on_collision_exit"""

        newobject: GameObject = GameObject()
        newobject.add_tag("selected")
        self.object.field.selected_units.add(newobject, False)
        self.object.on_collision_exit(newobject)
        self.assertFalse(
            newobject.check_tag("selected")
            and newobject.id in [obj.id for obj in self.object.field.selected_units],
            "Неправильный ответ на тесте 10, в методе on_collision_exit (SelectionFrame)",
        )


if __name__ == "__main__":
    unittest.main()
