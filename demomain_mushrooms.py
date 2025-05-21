"""ТЕСТ ГРИБОВ"""

from random import randint
import sys
import os
import pyray
sys.path.append(os.getcwd())
from baselogic.colliders import Collider
from baselogic.math import Vector2, Vector2Int, vector2_to_vector2int
from baselogic.objects import RectObject
from baselogic.render import PyrayRenderRect
from baselogic.scene import SceneManager
from baselogic.utils import CameraMover
from baselogic.fps import FPSmanager
from field.field import Field
from mushrooms.population_manager import MushroomPopulationManager
from mushrooms import get_coefficient
from moving import get
import g_field
class Selectable(RectObject):
    def __init__(
        self,
        name="rectangle",
        position=Vector2(),
        size=Vector2(),
        z_index=0,
        collider=Collider(Vector2(0, 0), Vector2(1, 1), 0),
        display=PyrayRenderRect,
        is_active=True,
        color=None,
        tags=None,
        hp = 5
    ):
        super().__init__(
            name, position, size, z_index, collider, display, is_active, color, tags
        )
        self.hp = hp
        self.add_tag("unit", "selectable")
        #if position.x != 0 and position.y != 0:
            #print(position/ Vector2(16, 16))
        g_field.scene1.objects.get_first_by_name("field").change_passability_rect(vector2_to_vector2int(position/ Vector2(16, 16)) , Vector2Int(1, 1), 0)

    def update(self):
        if self.check_tag("selected"):
            self.color[3] = 255
        else:
            self.color[3] = 80
        #print(self.hp)
        if self.hp <= 0:
            self.tags.add("delete")
            g_field.scene1.objects.get_first_by_name("field").change_passability_rect(vector2_to_vector2int(self.position/ Vector2(16, 16)) , Vector2Int(1, 1), 1)

    def get_hp(self):
        return self.hp
    
    def change_hp(self, delta):
        self.hp += delta



def main() -> None:
    """Главная функция, в которой создаются сущности сцен, игровых объектов и объектов интерфейса"""

    x = 63
    y = 63

    window_size = Vector2(800, 600)

    pyray.init_window(int(window_size.x), int(window_size.y), "game")

    manager = SceneManager()
    fpsmanager = FPSmanager()
    mushroomsmanager = MushroomPopulationManager(g_field.scene1)
    fpsmanager.set_fps(30)
    fpsmanager.rare_event_frames = 5

    g_field.scene1.objects.add(Field(field_size=Vector2Int(x, y)))
    #g_field.scene1.objects.add(Walker())
    for k in range(63):
        print(f"№{k}")
        g_field.scene1.objects.add(
            Selectable(
                name="rect",
                position=Vector2(
                    k * 16, 0 * 16
                ),
                size=Vector2(15, 15),
                color=[233, 67, 105, 255],
                tags = {"unit", "can_capture", "good", "building"}
            ), 
        )
    """g_field.scene1.objects.add(
        Selectable(
            name="rect",
            position=Vector2(
                3 * 16, 3 * 16
            ),
            size=Vector2(15, 15),
            color=[233, 67, 105, 255],
            tags = {"unit", "can_capture", "good", "building"}
        ), 
    )"""
    g_field.scene1.objects.add(
        CameraMover(max_scale=4, min_scale=1.5, max_bound=Vector2(16 * x, 16 * y))
    )
    manager.add_scene(g_field.scene1)
    manager.change_scene("scene1")
    #time.sleep(2)
    get.request("new", scene = g_field.scene1)
    while not pyray.window_should_close():
        #print(scene1.objects.get_by_id(2).is_aggresive)
        if fpsmanager.tick():
            mushroomsmanager.update()
            manager.current_scene.update()
            pyray.begin_drawing()
            pyray.clear_background((0, 0, 0, 255))
            manager.current_scene.draw()
            pyray.end_drawing()


if __name__ == "__main__":
    get_coefficient.request("start")
    get.request("start")
    try:
        main()
    finally:
        get_coefficient.request("stop")
        get.request("stop")
