"""Модуль с классом игрового поля"""

import copy

import pyray
from baselogic.colliders import Collider
from baselogic.math import Vector2, Vector2Int
from baselogic.objects import Camera, GameObject, RectObject
from baselogic.render import PyrayRenderRect
from baselogic.scene import GameObjectList, SceneManager
from tiles.tiles import Tile
from units.units import MovingBehaviour, AbstractUnit


class SelectionFrame(RectObject):
    """Класс рамки выделения. Используется для выделения юнитов"""

    def __init__(
        self,
        name="select frame",
        position=Vector2(),
        size=Vector2(),
        z_index=9,
        collider=Collider(Vector2(0, 0), Vector2(1, 1), 0),
        display=PyrayRenderRect,
        is_active=True,
        color=(40, 60, 180, 100),
        tags=None,
    ):
        super().__init__(
            name, position, size, z_index, collider, display, is_active, color, tags
        )
        self.start_position: Vector2
        self.camera: Camera
        self.field: Field
        self.add_tag("no-hover", "select-frame")

    def start_selection(self, position: Vector2, field):
        """Начать выделение

        :param position: Начальная точка рамки
        :type position: Vector2
        :param field: Поле, к которому принадлежит рамка
        :type field: _type_
        """
        for unit in field.selected_units:
            unit.remove_tag("selected")
        field.selected_units = GameObjectList()

        self.is_active = True
        self.start_position = position

        self.camera = SceneManager().current_scene.camera
        self.field = field

    def end_selection(self):
        """Закончить выделение"""

        self.is_active = False
        self.size = Vector2(0, 0)
        for unit in self.field.selected_units:
            unit.collizions.remove(self.id)
        self.collizions = set()

    def update(self):
        super().update()

        screen_cursor_position = pyray.get_mouse_position()
        cursor_position = self.camera.screen_to_world_point(
            Vector2(screen_cursor_position.x, screen_cursor_position.y)
        )
        delta_position = cursor_position - self.start_position

        self.size = Vector2(abs(delta_position.x), abs(delta_position.y))
        self.position = Vector2(
            self.start_position.x + min(0, delta_position.x),
            self.start_position.y + min(0, delta_position.y),
        )

    def on_collision_enter(self, gameobject: GameObject):
        if gameobject.check_tag("unit", "selectable") and not gameobject.check_tag(
            "selected"
        ):
            gameobject.add_tag("selected")
            self.field.selected_units.add(gameobject, False)

    def on_collision_exit(self, gameobject: GameObject):
        if gameobject.check_tag("selected"):
            gameobject.remove_tag("selected")
            self.field.selected_units.remove_by_id(gameobject.id)


class Field(GameObject):
    """Класс поля"""

    def __init__(
        self,
        tile_folder: str = "images/",
        name: str = "field",
        position: Vector2 = Vector2(0, 0),
        tile_size: Vector2 = Vector2(16, 16),
        field_size: Vector2Int = Vector2Int(100, 100),
        tile_passability_map: list[list[float | int]] = None,
        z_index: int = 10,
        collider: Collider | None = Collider(Vector2(0, 0), Vector2(1, 1), 0),
        is_active: bool = True,
        color: list[int] = [255, 255, 255, 255],
        tags: set[str] = None,
    ) -> None:
        super().__init__(
            name,
            position,
            Vector2(tile_size.x * field_size.x, tile_size.y * field_size.y),
            z_index,
            collider,
            None,
            is_active,
            color,
            tags,
        )

        self.tile_folder: str = tile_folder
        self.tile_size: Vector2 = copy.copy(tile_size)
        self.field_size: Vector2Int = copy.copy(field_size)
        self._passability_map: list[list[float]] = [
            [float(1) for _ in range(field_size.y)] for _ in range(field_size.x)
        ]
        self._tile_map: list[list[Tile]] = [
            [None for _ in range(self.field_size.y)] for _ in range(self.field_size.x)
        ]
        self.selection_frame: SelectionFrame
        self.selected_units: GameObjectList
        self.selection_button: pyray.MouseButton
        self.move_button: pyray.MouseButton
        if not tile_passability_map is None:
            for i in range(int(field_size.x)):
                for j in range(int(field_size.y)):
                    self._passability_map[i][j] = float(tile_passability_map[i][j])
        self.passability_changed: bool = True
        self.add_tag("no-hover", "field")

    def start(self):
        for i in range(int(self.field_size.x)):
            for j in range(int(self.field_size.y)):
                self._tile_map[i][j] = Tile(
                    float(self._passability_map[i][j]),
                    f"{self.tile_folder}tile_{float(self._passability_map[i][j])}.png",
                    f"tile_{float(self._passability_map[i][j])}",
                    Vector2(self.tile_size.x * i, self.tile_size.y * j),
                    Vector2(self.tile_size.x, self.tile_size.y),
                    Vector2(0, 0),
                    Vector2(self.tile_size.x, self.tile_size.y),
                    0,
                    -1,
                    None,
                )
                SceneManager().current_scene.objects.add(self._tile_map[i][j], False)

        self.selection_frame = SelectionFrame(is_active=False)
        SceneManager().current_scene.objects.add(self.selection_frame, False)

        self.selected_units = GameObjectList()

        self.selection_button = pyray.MouseButton.MOUSE_BUTTON_LEFT
        self.move_button = pyray.MouseButton.MOUSE_BUTTON_RIGHT

    def update(self):

        if (
            pyray.is_mouse_button_down(self.selection_button)
            and not self.selection_frame.is_active
        ):
            self.selection_frame.start_selection(
                SceneManager().current_scene.camera.screen_to_world_point(
                    Vector2(pyray.get_mouse_position().x, pyray.get_mouse_position().y)
                ),
                self,
            )

        elif (
            pyray.is_mouse_button_up(self.selection_button)
            and self.selection_frame.is_active
        ):
            self.selection_frame.end_selection()

    def on_hover(self, cursor_position):

        if pyray.is_mouse_button_pressed(self.move_button):
            for unit in self.selected_units:
                for action in unit.actions:
                    if isinstance(action, MovingBehaviour):
                        action.action(unit, cursor_position)

    def get_tile(self, position: Vector2) -> Tile:
        """Возвращает тайл, который находится в указанной позиции

        :param position: Позиция
        :type position: Vector2
        :return: Тайл
        :rtype: Tile
        """

        return self._tile_map[int((position.x - self.position.x) // self.tile_size.x)][
            int((position.y - self.position.y) // self.tile_size.y)
        ]

    def change_passability(self, position: Vector2Int, value: float) -> None:
        """Меняет проходимость тайла

        :param position: Позиция тайла в массиве
        :type position: Vector2Int
        :param value: Новое значение проходимости
        :type value: float
        """

        self._passability_map[position.x][position.y] = value
        self._tile_map[position.x][position.y].set_passability(value)
        self.passability_changed = True

    def get_map(self) -> list[list[float]]:
        """Возвращает массив проходимости тайлов

        :return: Массив
        :rtype: list[list[float]]
        """

        return self._passability_map
