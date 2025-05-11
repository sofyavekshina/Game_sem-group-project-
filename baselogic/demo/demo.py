"""Файл с демонстрацией работы базовой логики"""

import time
import sys
import os
import pyray


# Добавляем папку с проектом в список директорий для поиска импортов (Иначе ничего не работает)
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from baselogic import math
from baselogic.colliders import Collider
from baselogic.math import Vector2, Vector2Int
from baselogic.objects import Camera, ImageObject, RectObject, TextObject, GameObject
from baselogic.render import PyrayRenderImage, PyrayRenderRect, RenderImage, RenderRect
from baselogic.scene import Scene, SceneManager


class MovableImage(ImageObject):
    """Класс движущегося изображения"""

    def __init__(
        self,
        path: str = "",
        name: str = "image",
        position: Vector2 = Vector2(0, 0),
        size: Vector2 = Vector2(0, 0),
        scale: float | int = 1.0,
        z_index: int = 0,
        collider: Collider | None = Collider(Vector2(0, 0), Vector2(1, 1)),
        display: type[RenderImage] | None = PyrayRenderImage,
        is_active: bool = True,
        color: tuple[int] = (255, 255, 255, 255),
        tags: set[str] = None,
    ) -> None:
        super().__init__(
            path, name, position, size, scale, z_index, collider, display, is_active, color, tags
        )

        # Инициализируем нужные переменные
        self.move_dict = {
            pyray.KeyboardKey.KEY_W: Vector2(0, -300),
            pyray.KeyboardKey.KEY_S: Vector2(0, 300),
            pyray.KeyboardKey.KEY_D: Vector2(300, 0),
            pyray.KeyboardKey.KEY_A: Vector2(-300, 0),
        }
        self.zindex_dict = {
            pyray.KeyboardKey.KEY_R: 1,
            pyray.KeyboardKey.KEY_F: -1,
        }
        self.scale_dict = {
            pyray.KeyboardKey.KEY_T: 0.3,
            pyray.KeyboardKey.KEY_G: -0.3,
        }
        self.colors = [
            (255, 255, 255, 255),
            (255, 0, 0, 255),
            (0, 255, 0, 255),
            (0, 0, 255, 255),
        ]
        self.current_color = 0
        self.text_object: TextObject

    def start(self):
        # При наследовании от ImageObject при переопределении методов
        # start, end и update необходимо вызывать их через super()
        # При наследовании от TextObject нужно вызывать методы start и end
        super().start()

        self.text_object = (
            SceneManager().current_scene.uiobjects.get_first_by_name("txt")
        )

    def move(self):
        """Метод, который отвечает за изменение объекта при нажатии клавиш"""

        for key, val in self.move_dict.items():
            if pyray.is_key_down(key):
                # Умножаем значение на math.deltatime, чтобы за одну
                # секунду значение переменой изменилось ровно на val
                self.position += val * math.deltatime

        for key, val in self.zindex_dict.items():
            if pyray.is_key_pressed(key):
                # Теперь можно изменять z_index объекта напрямую (используйте z_index без
                # нижнего подчёркивания, несмотря на то, что vscode подсказывает _z_index)
                self.z_index += val
                self.collider.z_index += val

        for key, val in self.scale_dict.items():
            if pyray.is_key_down(key):
                self.scale += val * math.deltatime

    def update(self):
        super().update()

        # Каждый тик вызываем метод move
        self.move()

    def on_hover(self, cursor_position):
        # При наведении на объект проверяем нажатия кнопок мыши (Нарушение принципов SOLID)
        if pyray.is_mouse_button_pressed(pyray.MouseButton.MOUSE_BUTTON_LEFT):
            # Если нажали левую кнопку мыши, меняем цвет изображения
            self.current_color = (self.current_color + 1) % len(self.colors)
            self.color = self.colors[self.current_color]

        elif pyray.is_mouse_button_pressed(pyray.MouseButton.MOUSE_BUTTON_RIGHT):
            # Если нажали правую кнопку мыши, переключаем сцену (Нарушение принципов SOLID)
            if SceneManager().current_scene.name == "scene1":
                SceneManager().change_scene("scene2")
            else:
                SceneManager().change_scene("scene1")

    def on_collision_enter(self, gameobject):
        # При колизии с другим объектом, меняем текст TextObjectа
        if not self.text_object is None:
            self.text_object.text = f"collision enter with {gameobject.name}"
            print(f"collision enter with {gameobject.name}")

    def on_collision_stay(self, gameobject):
        # При колизии с другим объектом, меняем текст TextObjectа
        if not self.text_object is None:
            self.text_object.text = f"collision stay with {gameobject.name}"

    def on_collision_exit(self, gameobject):
        # При колизии с другим объектом, меняем текст TextObjectа
        if not self.text_object is None:
            self.text_object.text = f"collision exit with {gameobject.name}"


class CameraMover(GameObject):
    """Класс, который отвечает за движение камеры"""

    def __init__(
        self,
        name: str = "camera mover",
        is_active: bool = True,
        tags: set[str] = None,
    ) -> None:
        super().__init__(
            name, Vector2(), Vector2(), 0, None, None, is_active, (0, 0, 0, 0), tags
        )

        self.move_dict = {
            pyray.KeyboardKey.KEY_UP: Vector2(0, -1000),
            pyray.KeyboardKey.KEY_DOWN: Vector2(0, 1000),
            pyray.KeyboardKey.KEY_RIGHT: Vector2(1000, 0),
            pyray.KeyboardKey.KEY_LEFT: Vector2(-1000, 0),
        }
        self.zoom_dict = {
            pyray.KeyboardKey.KEY_E: 1,
            pyray.KeyboardKey.KEY_Q: -1,
        }
        self.camera: Camera

    def start(self):
        self.camera = SceneManager().current_scene.camera

    def move(self):
        """Метод, который отвечает за изменение камеры при нажатии клавиш"""

        for key, val in self.move_dict.items():
            if pyray.is_key_down(key):
                self.camera.position += val / self.camera.scale * math.deltatime

        for key, val in self.zoom_dict.items():
            if pyray.is_key_down(key):
                self.camera.scale *= 1 + (val * math.deltatime)

    def update(self):
        self.move()


class MoveToCenterButton(RectObject):
    """Кнопка, при нажатии на которую камера возвращается в начальное положение"""

    def __init__(
        self,
        name: str = "rectangle",
        position: Vector2 = Vector2(0, 0),
        size: Vector2 = Vector2(0, 0),
        z_index: int = 0,
        collider: Collider | None = Collider(Vector2(0, 0), Vector2(1, 1)),
        display: type[RenderRect] | None = PyrayRenderRect,
        is_active: bool = True,
        color: tuple[int] = (255, 255, 255, 255),
        tags: set[str] = None,
    ) -> None:
        super().__init__(name, position, size, z_index, collider, display, is_active, color, tags)

        self.camera: Camera

    def start(self):
        self.camera = SceneManager().current_scene.camera

    def on_hover(self, cursor_position):
        # При наведении на объект проверяем нажатие
        if pyray.is_mouse_button_pressed(pyray.MouseButton.MOUSE_BUTTON_LEFT):
            # Если нажали левую кнопку мыши, меняем положение камеры на (0, 0)
            self.camera.position = Vector2(0, 0)


def main() -> None:
    """Главная функция, в которой создаются сущности сцен, игровых объектов и объектов интерфейса"""

    window_size = Vector2Int(800, 600)

    # SceneManager - это singleton. При вызове со скобками возвращает единственный экземпляр класса
    manager = SceneManager()

    # Создаём первую сцену и добавляем туда объекты
    scene1 = Scene(name="scene1", camera=Camera(size=window_size))
    scene1.objects.add(
        RectObject(
            name="rect",
            position=Vector2(300, 300),
            size=Vector2(50, 50),
            color=(233, 67, 105, 255),
        )
    )
    scene1.objects.add(
        MovableImage(
            path="baselogic/demo/image.jpg",
            name="img",
            position=Vector2(470, 290),
            size=Vector2(100, 100),
            scale=0.1,
        )
    )
    scene1.objects.add(CameraMover())
    # Добавляем объекты в пользовательский интерфейс
    scene1.uiobjects.add(MoveToCenterButton("mtcb", Vector2(10, 560), Vector2(100, 30)))
    scene1.uiobjects.add(
        TextObject(
            "baselogic/demo/Roboto-Regular.ttf",
            "txt",
            "Hello",
            20,
            3,
            Vector2(10, 570),
            Vector2(100, 30),
            color=(100, 100, 100, 255),
        )
    )
    # Добавляем тексту тег "no-hover", чтобы он не перекрывал кнопку при нажатии
    scene1.uiobjects.get_first_by_name("txt").add_tag("no-hover")
    # Добавляем сцену в список сцен
    manager.add_scene(scene1)

    # Создаём вторую сцену и добавляем туда объекты
    scene2 = Scene(name="scene2", camera=Camera(size=window_size))
    scene2.objects.add(
        RectObject(
            name="rect2",
            position=Vector2(500, 400),
            size=Vector2(75, 50),
            color=(101, 67, 200, 255),
            z_index=1,
        )
    )
    scene2.objects.add(
        MovableImage(
            path="baselogic/demo/image.jpg",
            name="img2",
            position=Vector2(500, 300),
            size=Vector2(80, 80),
            scale=0.3,
        )
    )
    scene2.objects.add(CameraMover())
    # Добавляем сцену в список сцен
    manager.add_scene(scene2)

    pyray.init_window(window_size.x, window_size.y, "game")

    # Включаем первую сцену
    manager.change_scene("scene1")

    while not pyray.window_should_close():
        # Записываем текущее время
        tm = time.time()

        # Обновляем все объекты в текущей сцене
        manager.current_scene.update()

        pyray.begin_drawing()

        pyray.clear_background((0, 0, 0, 255))

        # Отображаем все объекты в текущей сцене
        manager.current_scene.draw()

        pyray.end_drawing()

        # Считаем сколько продлился один кадр и записываем значение в переменную math.deltatime
        math.deltatime = time.time() - tm


if __name__ == "__main__":
    main()
