"""Модуль с классами построек"""

from copy import copy

import pyray
from baselogic.colliders import Collider
from baselogic.events import EventManager
from baselogic.math import (
    Vector2,
    Vector2Int,
    vector_max,
    vector_min,
)
from baselogic.objects import Camera, GameObject, ImageObject
from baselogic.render import PyrayRenderImage
from baselogic.scene import SceneManager
from field.field import Field
from healthbar.healthbar import HealthBar


class BuildingPreview(ImageObject):
    """Класс предварительного просмотра постройки здания"""

    def __init__(
        self,
        building=None,
        name="building preview",
        position=Vector2(),
        z_index=11,
        display=PyrayRenderImage,
        is_active=True,
        can_place_color=None,
        cannot_place_color=None,
        tags=None,
    ):
        super().__init__(
            building.path,
            name,
            position,
            building.scale,
            z_index,
            building.collider,
            display,
            is_active,
            can_place_color,
            tags,
        )

        self.can_place_color: list[int] = (
            [0, 255, 0, 200] if can_place_color is None else copy(can_place_color)
        )
        self.cannot_place_color: list[int] = (
            [255, 0, 0, 200] if cannot_place_color is None else copy(cannot_place_color)
        )
        self.size_tiles: Vector2Int = building.size_tiles
        self.camera: Camera
        self.field: Field
        self.building: Building = building

        self.place_button: pyray.MouseButton = pyray.MouseButton.MOUSE_BUTTON_LEFT

        self.no_copy += ["camera", "field"]
        self.add_tag("building-preview")

    def start(self):
        """start"""
        super().start()
        self.camera = SceneManager().current_scene.camera
        self.field = SceneManager().current_scene.objects.get_first_by_tag("field")

    def update(self):
        """update"""
        self.position = self.field.get_tile_position(
            vector_max(
                vector_min(
                    self.camera.get_mouse_position_world(),
                    self.field.position
                    + self.field.size
                    - Vector2(self.size_tiles) * self.field.tile_size,
                ),
                self.field.position,
            )
        )
        if len(self.collizions) == 0:
            self.color = self.can_place_color
            if pyray.is_mouse_button_pressed(self.place_button):
                self.building.place(self.position)
                self.end()
        else:
            self.color = self.cannot_place_color
    
    def on_collision_enter(self, gameobject: GameObject):
        if gameobject.name == "projectile":
            self.collizions.remove(gameobject.id)

    def end(self):
        """end"""
        super().end()
        self.add_tag("delete")
        self.is_active = False


class Building(ImageObject):
    """Класс здания"""

    def __init__(
        self,
        path="",
        max_health: int = 12,
        price: int = 2,
        size_tiles: Vector2Int = Vector2Int(1, 1),
        name="building",
        scale=1,
        z_index=0,
        collider=Collider(),
        display=PyrayRenderImage,
        is_active=False,
        color=None,
        selected_color: list[int] = None,
        tags=None,
    ):
        super().__init__(
            path,
            name,
            Vector2(),
            scale,
            z_index,
            collider,
            display,
            is_active,
            color,
            tags,
        )

        self.position_tiles: Vector2Int
        self.size_tiles: Vector2Int = copy(size_tiles)
        self.max_health: int = int(max_health)
        self.health: int = int(max_health)
        self.price: int = int(price)
        self.selected_color: list[int] = (
            [200, 200, 200, 255] if selected_color is None else copy(selected_color)
        )
        self.usual_color: list[int] = copy(self.color)
        self.preview: BuildingPreview = None
        self.health_bar: HealthBar = None
        self.field: Field = None

        self.no_copy.append("field")
        self.add_tag("building", "unit", "selectable", "can_capture", "good")

    def awake(self):
        """awake"""
        self.field = SceneManager().current_scene.objects.get_first_by_tag("field")

    def start(self) -> None:
        """start"""
        super().start()

        EventManager().building_event(is_building=True)
        self.is_active = False
        self.field.can_select = False

        self.preview = BuildingPreview(building=self)
        SceneManager().current_scene.objects.add(self.preview, False)

        self.health_bar = HealthBar(self.max_health, self.max_health)
        SceneManager().current_scene.objects.add(self.health_bar, False)

    def place(self, position: Vector2) -> None:
        """Установить здание

        :param position: Позиция тайла
        :type position: Vector2
        """
        EventManager().building_event(is_building=False)
        self.is_active = True
        self.position_tiles = Vector2Int(
            position.x // self.field.tile_size.x, position.y // self.field.tile_size.y
        )
        self.position = position
        self.health_bar.position = Vector2(
            self.position.x + self.size.x / 2 - self.health_bar.size.x / 2,
            self.position.y + self.size.y / 2,
        )
        self.field.change_passability_rect(self.position_tiles, self.size_tiles, 0)
        self.field.can_select = True

    def destroy(self) -> None:
        self.field.change_passability_rect(self.position_tiles, self.size_tiles, 1)
        self.is_active = False
        self.health_bar.end()
        self.add_tag("delete")

    def update(self) -> None:
        """update"""
        if self.health <= 0:
            self.destroy()
        if self.check_tag("selected"):
            self.color = self.selected_color
        else:
            self.color = self.usual_color

    def get_hp(self):
        return self.health

    def change_hp(self, delta):
        self.health += delta
        self.health_bar.health = self.health


class MainBuilding(Building):
    def __init__(
        self,
        position=Vector2(),
        max_health=20,
        z_index=0,
        collider=Collider(Vector2(0, 0), Vector2(1, 1), 0),
        display=PyrayRenderImage,
        is_active=True,
        color=None,
        tags=None,
    ):
        super().__init__(
            "textures/mainbuilding.png",
            max_health,
            0,
            Vector2Int(1, 1),
            "mainbuilding",
            1,
            z_index,
            collider,
            display,
            is_active,
            color,
            None,
            tags,
        )

        self.position = copy(position)

        self.add_tag("main-building")
        self.remove_tag("selectable")

    def start(self) -> None:
        """start"""
        ImageObject.start(self)
        self.position_tiles = Vector2Int(
            self.position.x // self.field.tile_size.x,
            self.position.y // self.field.tile_size.y,
        )
        self.field.change_passability_rect(self.position_tiles, self.size_tiles, 0)

        self.health_bar = HealthBar(self.max_health, self.max_health)
        self.health_bar.position = Vector2(
            self.position.x + self.size.x / 2 - self.health_bar.size.x / 2,
            self.position.y + self.size.y / 2,
        )
        SceneManager().current_scene.objects.add(self.health_bar, False)

    def update(self) -> None:
        """update"""
        if self.health <= 0:
            EventManager().game_over(win=False)
