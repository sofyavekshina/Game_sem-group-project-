"""Тестирование файла field.py"""

import unittest

from unittest.mock import patch
from baselogic.objects import *
from baselogic.colliders import Collider
from baselogic.scene import GameObjectList, Scene
from baselogic.render import Render, PyrayRenderRect
from baselogic.math import Vector2
from managers.fonts import FontManager
from field.field import *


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
            self.object.name == "select frame"
            and str(self.object.position) == "0.0 0.0"
            and str(self.object.size) == "0.0 0.0"
            and self.object._z_index == 9
            and str(self.object.collider.position) == "0.0 0.0"
            and str(self.object.collider.size) == "1.0 1.0"
            and self.object.collider._z_index == 0
            and self.object.display.__name__ == "PyrayRenderRect"
            and self.object.is_active == True
            and self.object.color == (40, 60, 180, 100)
            and self.object.tags == {"no-hover", "select-frame"}
            and str(self.object._absolute_collider.position) == "0.0 0.0"
            and str(self.object._absolute_collider.size) == "1.0 1.0"
            and self.object.collizions == set()
            and self.object.awakened == False
            and self.object.object_list == None
            and self.object.object_list_index == None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 254,
            "Неправильный ответ на тесте 1, в методе __init__ (SelectionFrame)",
        )

    def test02_init(self):
        """Тестирование метода __init__"""

        self.assertTrue(
            self.object.name == "test"
            and str(self.object.position) == "10.0 10.0"
            and str(self.object.size) == "10.0 10.0"
            and self.object._z_index == 10
            and str(self.object.collider.position) == "10.0 10.0"
            and str(self.object.collider.size) == "10.0 10.0"
            and self.object.collider._z_index == 5
            and self.object.display.__name__ == "PyrayRenderRect"
            and self.object.is_active == True
            and self.object.color == (10, 10, 10, 10)
            and self.object.tags == {"a", "b", "c", "no-hover", "select-frame"}
            and str(self.object._absolute_collider.position) == "10.0 10.0"
            and str(self.object._absolute_collider.size) == "10.0 10.0"
            and self.object.collizions == set()
            and self.object.awakened == False
            and self.object.object_list == None
            and self.object.object_list_index == None
            and self.object.no_copy == ["object_list", "object_list_index", "id"]
            and self.object.id == 259,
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
            str(self.object.size) == "7.5 7.5"
            and str(self.object.position) == "10.0 10.0",
            "Неправильный ответ на тесте 7, в методе update (SelectionFrame)",
        )

    @patch("pyray.get_mouse_position")
    def test08_update(self, mock_get_mouse_position):
        """Тестирование метода update"""

        mock_get_mouse_position.return_value = Vector2(5, 5)
        self.object.update()
        self.assertTrue(
            str(self.object.size) == "2.5 2.5"
            and str(self.object.position) == "10.0 10.0",
            "Неправильный ответ на тесте 8, в методе update (SelectionFrame)",
        )

    def test09_on_collision_enter(self):
        """Тестирование метода on_collision_enter"""

        object: GameObject = GameObject()
        object.add_tag("unit", "movable")
        self.object.on_collision_enter(object)
        self.assertTrue(
            object.check_tag("selected")
            and object.id in [obj.id for obj in self.object.field.selected_units],
            "Неправильный ответ на тесте 9, в методе on_collision_enter (SelectionFrame)",
        )

    def test10_on_collision_enter(self):
        """Тестирование метода on_collision_enter"""

        object: GameObject = GameObject()
        self.object.on_collision_enter(object)
        self.assertTrue(
            not object.check_tag("selected")
            and not object.id in [obj.id for obj in self.object.field.selected_units],
            "Неправильный ответ на тесте 10, в методе on_collision_enter (SelectionFrame)",
        )

    def test09_on_collision_exit(self):
        """Тестирование метода on_collision_exit"""

        object: GameObject = GameObject()
        object.add_tag("unit", "movable", "selected")
        self.object.on_collision_exit(object)
        self.assertTrue(
            not object.check_tag("selected")
            and not object.id in [obj.id for obj in self.object.field.selected_units],
            "Неправильный ответ на тесте 9, в методе on_collision_exit (SelectionFrame)",
        )

    def test10_on_collision_exit(self):
        """Тестирование метода on_collision_exit"""

        object: GameObject = GameObject()
        object.add_tag("selected")
        self.object.field.selected_units.add(object, False)
        self.object.on_collision_exit(object)
        self.assertTrue(
            object.check_tag("selected")
            and object.id in [obj.id for obj in self.object.field.selected_units],
            "Неправильный ответ на тесте 10, в методе on_collision_exit (SelectionFrame)",
        )


class Test2Field(unittest.TestCase):
    """Тестирование класса Field"""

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
        self.field: GameObject = Field(
            name="testfield",
            position=Vector2(10, 10),
            tile_size=Vector2(2, 2),
            field_size=Vector2Int(2, 2),
            tile_passability_map=[[2, 2], [2, 2]],
            z_index=10,
            collider=Collider(Vector2(10, 0), Vector2(1, 1), 10),
            is_active=False,
            color=(255, 255, 255, 255),
            tags=None,
        )
        self.field.selected_units = self.objectlist
        self.object: GameObject = SelectionFrame(
            name="test",
            position=Vector2(10, 10),
            size=Vector2(10, 10),
            z_index=10,
            collider=Collider(Vector2(10, 10), Vector2(10, 10), 5),
            display=PyrayRenderRect(),
            is_active=True,
            color=(10, 10, 10, 10),
            tags={"a", "b", "c"},
        )
        self.object.field = self.field
        self.object.camera = self.camera
        self.object.start_position = Vector2(10, 10)
        self.field.selection_frame = self.object
        self.field.selection_button = None
        self.field.move_button = None

    def test01_init(self):
        """Тестирование метода __init__"""

        self.field: GameObject = Field()
        self.assertTrue(
            self.field.name == "field"
            and str(self.field.position) == "0.0 0.0"
            and str(self.field.size) == "0.0 0.0"
            and str(self.field.tile_size) == "0.0 0.0"
            and str(self.field.field_size) == "0 0"
            and str(self.field.collider.position) == "0.0 0.0"
            and str(self.field.collider.size) == "1.0 1.0"
            and self.field._passability_map == []
            and self.field._tile_map == []
            and self.field.passability_changed == True
            and self.field._z_index == 10
            and self.field.collider._z_index == 0
            and self.field.display == None
            and self.field.is_active == True
            and self.field.color == (255, 255, 255, 255)
            and self.field.tags == {"no-hover", "field"}
            and str(self.field._absolute_collider.position) == "0.0 0.0"
            and str(self.field._absolute_collider.size) == "1.0 1.0"
            and self.field.collizions == set()
            and self.field.awakened == False
            and self.field.object_list == None
            and self.field.object_list_index == None
            and self.field.no_copy == ["object_list", "object_list_index", "id"]
            and self.field.id == 319,
            "Неправильный ответ на тесте 1, в методе __init__ (Field)",
        )

    def test02_init(self):
        """Тестирование метода __init__"""

        self.assertTrue(
            self.field.name == "testfield"
            and str(self.field.position) == "10.0 10.0"
            and str(self.field.size) == "4.0 4.0"
            and str(self.field.tile_size) == "2.0 2.0"
            and str(self.field.field_size) == "2 2"
            and str(self.field.collider.position) == "10.0 0.0"
            and str(self.field.collider.size) == "1.0 1.0"
            and self.field._passability_map == [[2.0, 2.0], [2.0, 2.0]]
            and self.field._tile_map == [[None, None], [None, None]]
            and self.field.passability_changed == True
            and self.field._z_index == 10
            and self.field.collider._z_index == 10
            and self.field.display == None
            and self.field.is_active == False
            and self.field.color == (255, 255, 255, 255)
            and self.field.tags == {"no-hover", "field"}
            and str(self.field._absolute_collider.position) == "10.0 0.0"
            and str(self.field._absolute_collider.size) == "1.0 1.0"
            and self.field.collizions == set()
            and self.field.awakened == False
            and self.field.object_list == None
            and self.field.object_list_index == None
            and self.field.no_copy == ["object_list", "object_list_index", "id"]
            and self.field.id == 323,
            "Неправильный ответ на тесте 2, в методе __init__ (Field)",
        )

    @patch("pyray.is_mouse_button_down")
    @patch("field.field.SelectionFrame.start_selection")
    def test03_on_hover(self, mock_is_mouse_button_down, mock_start_selection):
        """Тестирование метода on_hover"""

        mock_is_mouse_button_down.return_value = True
        self.field.selection_frame.is_active = False
        self.field.on_hover(Vector2())
        mock_start_selection.assert_called_once()
        self.assertTrue(1, "Неправильный ответ на тесте 3, в методе on_hover (Field)")

    @patch("pyray.is_mouse_button_down")
    @patch("pyray.is_mouse_button_up")
    @patch("field.field.SelectionFrame.end_selection")
    def test04_on_hover(
        self, mock_is_mouse_button_down, mock_is_mouse_button_up, mock_end_selection
    ):
        """Тестирование метода on_hover"""

        mock_is_mouse_button_down.return_value = False
        mock_is_mouse_button_up.return_value = True
        self.field.on_hover(Vector2())
        mock_end_selection.assert_called_once()
        self.assertTrue(1, "Неправильный ответ на тесте 4, в методе on_hover (Field)")

    @patch("pyray.is_mouse_button_down")
    @patch("pyray.is_mouse_button_up")
    @patch("pyray.is_mouse_button_pressed")
    @patch("units.action.AbstractAction.action")
    def test05_on_hover(
        self,
        mock_is_mouse_button_down,
        mock_is_mouse_button_up,
        mock_is_mouse_button_pressed,
        mock_action,
    ):
        """Тестирование метода on_hover"""

        mock_is_mouse_button_down.return_value = False
        mock_is_mouse_button_up.return_value = False
        self.field.selection_frame.is_active = False
        mock_is_mouse_button_pressed.return_value = True
        mock_action.return_value = None
        self.field.selected_units[0].actions = [MovingBehaviour()]
        self.field.on_hover(Vector2())
        mock_action.assert_called_once()
        self.assertTrue(1, "Неправильный ответ на тесте 5, в методе on_hover (Field)")

    def test06_get_tile(self):
        """Тестирование метода get_tile"""

        self.field._tile_map[1][1] = Tile(name="a", passability=1, path="text")
        self.assertTrue(
            self.field.get_tile(Vector2(13, 13)).name == "a",
            "Неправильный ответ на тесте 6, в методе get_tile (Field)",
        )

    def test07_get_tile(self):
        """Тестирование метода get_tile"""

        self.field._tile_map[0][0] = Tile(name="a", passability=1, path="text")
        self.assertTrue(
            self.field.get_tile(Vector2(11, 11)).name == "a",
            "Неправильный ответ на тесте 7, в методе get_tile (Field)",
        )

    def test08_change_passability(self):
        """Тестирование метода change_passability"""

        self.field._tile_map[0][0] = Tile(name="a", passability=1, path="text")
        self.field._passability_map[0][0] = 1
        self.field.change_passability(Vector2Int(0, 0), 2)
        self.assertTrue(
            self.field._tile_map[0][0]._Tile__passability == 2
            and self.field._passability_map[0][0] == 2,
            "Неправильный ответ на тесте 8, в методе change_passability (Field)",
        )

    def test09_change_passability(self):
        """Тестирование метода change_passability"""

        self.field._tile_map[0][0] = Tile(name="a", passability=1, path="text")
        self.field._passability_map[0][0] = 1
        self.field.change_passability(Vector2Int(0, 0), 1)
        self.assertTrue(
            self.field._tile_map[0][0]._Tile__passability == 1
            and self.field._passability_map[0][0] == 1,
            "Неправильный ответ на тесте 9, в методе change_passability (Field)",
        )

    def test10_get_map(self):
        """Тестирование метода get_map"""

        self.field = Field()
        self.assertTrue(
            self.field.get_map() == [],
            "Неправильный ответ на тесте 10, в методе get_map (Field)",
        )

    def test11_get_map(self):
        """Тестирование метода get_map"""

        self.assertTrue(
            self.field.get_map() == [[2, 2], [2, 2]],
            "Неправильный ответ на тесте 11, в методе get_map (Field)",
        )


if __name__ == "__main__":
    unittest.main()
