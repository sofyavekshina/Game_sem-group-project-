"""Модуль с классом игрового поля"""

import copy

import pyray
from baselogic.colliders import Collider
from baselogic.math import Vector2, Vector2Int
from baselogic.objects import Camera, GameObject, ProImageObject, RectObject
from baselogic.render import PyrayRenderRect
from baselogic.scene import GameObjectList, SceneManager
from tiles.tiles import Tile
from units.units import MovingBehaviour, AbstractUnit


class SelectionFrame(RectObject):
    """Класс рамки выделения. Используется для выделения юнитов"""

    def __init__(
        self,
        name="selection frame",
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
        self.add_tag("no-hover", "selection-frame")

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

        cursor_position = self.camera.get_mouse_position_world()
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
        tile_path: str = "textures/tile.png",
        name: str = "field",
        position: Vector2 = Vector2(0, 0),
        tile_size: Vector2 = Vector2(16, 16),
        field_size: Vector2Int = Vector2Int(100, 100),
        z_index: int = 10,
        is_active: bool = True,
        tags: set[str] = None,
    ) -> None:
        super().__init__(
            name,
            position,
            Vector2(tile_size.x * field_size.x, tile_size.y * field_size.y),
            z_index,
            None,
            None,
            is_active,
            None,
            tags,
        )

        self.tile_path: str = tile_path
        self.tile_image: ProImageObject
        self.tile_size: Vector2 = copy.copy(tile_size) #        <-
        self.field_size: Vector2Int = copy.copy(field_size) #   <-
        self._passability_map: list[list[float]] = [ #          <-
            [float(1) for _ in range(field_size.y)] for _ in range(field_size.x)
        ]
        self.selection_frame: SelectionFrame
        self.selected_units: GameObjectList
        self.selection_button: pyray.MouseButton = pyray.MouseButton.MOUSE_BUTTON_LEFT
        self.passability_changed: bool = True
        self.can_select: bool = True
        self.add_tag("no-hover", "field")

    def start(self):
        """start"""
        if (
            SceneManager().current_scene.objects.get_first_by_tag("selection-frame")
            is None
        ):
            self.selection_frame = SelectionFrame(is_active=False)
            SceneManager().current_scene.objects.add(self.selection_frame, False)

        if SceneManager().current_scene.objects.get_first_by_tag("tile-image") is None:
            self.tile_image = ProImageObject(
                self.tile_path,
                "tile image",
                self.position,
                self.size,
                Vector2(),
                self.size,
                0,
                -10,
                None,
                tags=set(["tile-image"]),
            )
            SceneManager().current_scene.objects.add(self.tile_image, False)

        self.selected_units = GameObjectList()

        self.selection_button = pyray.MouseButton.MOUSE_BUTTON_LEFT

    def update(self):
        """update"""
        if (
            pyray.is_mouse_button_up(self.selection_button)
            and self.selection_frame.is_active
        ):
            self.selection_frame.end_selection()

    def on_hover_stay(self, cursor_position):
        """on_hover_stay"""
        if (
            pyray.is_mouse_button_down(self.selection_button)
            and not self.selection_frame.is_active
            and self.can_select
        ):
            self.selection_frame.start_selection(
                SceneManager().current_scene.camera.get_mouse_position_world(),
                self,
            )

    def get_tile_position(self, position: Vector2) -> Tile:
        """Возвращает позицию тайла, который находится в указанной позиции

        :param position: Позиция
        :type position: Vector2
        :return: Позиция тайла
        :rtype: Vector2
        """

        return (position - self.position) // self.tile_size * self.tile_size

    def change_passability(self, position: Vector2Int, value: float) -> None:
        """Меняет проходимость тайла

        :param position: Позиция тайла в массиве
        :type position: Vector2Int
        :param value: Новое значение проходимости
        :type value: float
        """

        self._passability_map[position.x][position.y] = value
        self.passability_changed = True

    def change_passability_rect(
        self, position: Vector2Int, size: Vector2Int, value: float
    ) -> None:
        """Изменить проходимость нескольких тайлов

        :param position: Начальная позиция
        :type position: Vector2Int
        :param size: Сколько тайлов изменить
        :type size: Vector2Int
        :param value: Новое значение
        :type value: float
        """

        for i in range(position.x, position.x + size.x):
            for j in range(position.y, position.y + size.y):
                self._passability_map[i][j] = value
        self.passability_changed = True

    def get_map(self) -> list[list[float]]:
        """Возвращает массив проходимости тайлов

        :return: Массив
        :rtype: list[list[float]]
        """

        return self._passability_map
