"""Модуль с дополнительными классами"""

import copy
from typing import Any
import pyray
from baselogic.fps import FPSmanager
from baselogic.math import Vector2, vector_max, vector_min
from baselogic.objects import Camera, GameObject
from baselogic.scene import SceneManager


class CameraMover(GameObject):
    """Класс, который отвечает за взаимодействиде пользователя с камерой
    keyboard_events - словарь кнопок и функций, которые вызываются с
            заданными аргументами при нажатии на кнопку
    speed - скорость перемещения камеры в секунду
    min_bound - нижняя граница позиции камеры
    max_bound - верхняя граница позиции камеры
    scale_speed - скорость увеличения/уменьшения масштаба камеры
    min_scale - минимальное приближение камеры
    max_scale - максимальное приближение камеры
    camera - камера текущей сцены
    camera_center - центральная позиция камеры
    """

    def __init__(
        self,
        name: str = "camera mover",
        speed: float = 1000.0,
        min_bound: Vector2 = Vector2(),
        max_bound: Vector2 = Vector2(1600, 1600),
        scale_speed: float = 1.1,
        min_scale: float = 0.5,
        max_scale: float = 2,
        is_active: bool = True,
        tags: set = None,
    ):
        super().__init__(
            name, Vector2(), Vector2(), 0, None, None, is_active, None, tags
        )

        self.keyboard_events: dict[pyray.KeyboardKey, tuple[function, tuple[Any]]] = {
            pyray.KeyboardKey.KEY_W: (self.move, tuple([Vector2(0, -1)])),
            pyray.KeyboardKey.KEY_A: (self.move, tuple([Vector2(-1, 0)])),
            pyray.KeyboardKey.KEY_S: (self.move, tuple([Vector2(0, 1)])),
            pyray.KeyboardKey.KEY_D: (self.move, tuple([Vector2(1, 0)])),
        }
        self.speed: float = speed
        self.min_bound: Vector2 = copy.copy(min_bound)
        self.max_bound: Vector2 = copy.copy(max_bound)
        self.scale_speed: float = scale_speed
        self.min_scale: float = min_scale
        self.max_scale: float = max_scale
        self.camera: Camera
        self.camera_center: Vector2

        self.no_copy += ["keyboard_events", "camera"]

    def start(self) -> None:
        '''старт'''
        self.camera = SceneManager().current_scene.camera
        self.camera_center = (
            self.camera.position + (self.camera.size * self.camera.scale) / 2
        )

    def move(self, offset: Vector2) -> None:
        """Смещает положение камеры на вектор в секунду с учётом поля speed

        :param offset: Вектор
        :type offset: Vector2
        """

        self.camera_center = vector_max(
            vector_min(
                self.camera_center
                + (
                    offset
                    / self.camera.scale
                    * self.speed
                    * FPSmanager().get_deltatime()
                ),
                self.max_bound,
            ),
            self.min_bound,
        )

    def change_scale(self, scale: float) -> None:
        """Изменяет приближение камеры с учётом поля scale_speed

        :param scale: Множитель изменения
        :type scale: float
        """

        self.camera.scale = max(
            min(self.camera.scale * pow(self.scale_speed, scale), self.max_scale),
            self.min_scale,
        )
        self.camera.position = (
            self.camera_center - (self.camera.size / self.camera.scale) / 2
        )

    def update(self) -> None:
        '''обновление'''
        for key, (func, args) in self.keyboard_events.items():
            if pyray.is_key_down(key):
                func(*args)
            self.change_scale(0)
        wheel_move = pyray.get_mouse_wheel_move()
        if wheel_move != 0:
            self.change_scale(wheel_move)
