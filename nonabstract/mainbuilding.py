from baselogic.scene import SceneManager
from buildings.buildings import Building

class MainBuiding(Building):
    def destory(self):
        SceneManager.change_scene("scene0")