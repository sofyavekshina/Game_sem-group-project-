"""Модуль с классами для работы со сценами"""

import copy
from typing import Any, Self
import pyray
from baselogic.colliders import check_collision_force
from baselogic.fps import FPSmanager
from baselogic.math import Vector2
from baselogic.objects import Camera, GameObject
from random import shuffle

class GameObjectList:
    """Класс списка объектов.
    Отвечает за хранение объектов, поиск объектов, сортировку z_indexов объектов и коллайдеров.
    objects - список объектов
    z_index_sorted - список отсортированных по возрастанию поля z_index индексов объектов в изначальном массиве
    collider_sorted - список отсортированных по возрастанию поля collider.z_index индексов объектов в изначальном массиве
    """

    def __init__(
        self,
        objects: list[GameObject] = None,
        do_copy: bool = True,
        do_sort: bool = True,
        scene: Any | None = None,
    ):
        self.objects: list[GameObject] = (
            []
            if objects is None
            else (objects if not do_copy else copy.deepcopy(objects))
        )
        self.z_index_sorted: list[int] = list(range(0, len(self.objects)))
        self.collider_sorted: list[int] = list(range(0, len(self.objects)))
        self.scene: Scene | None = scene

        if not self.scene is None:
            for i, obj in enumerate(self.objects):
                obj.object_list = self
                obj.object_list_index = i

        if do_sort:
            i = 0
            while i < len(self.objects):
                j = 0
                while j + 1 < len(self.objects) - i:
                    if (
                        self.objects[self.z_index_sorted[j]]._z_index
                        > self.objects[self.z_index_sorted[j + 1]]._z_index
                    ):
                        self.z_index_sorted[j], self.z_index_sorted[j + 1] = (
                            self.z_index_sorted[j + 1],
                            self.z_index_sorted[j],
                        )
                    j += 1
                i += 1

            i = 0
            while i < len(self.objects):
                j = 0
                while j + 1 < len(self.objects) - i:
                    collider1 = self.objects[self.collider_sorted[j]].collider
                    collider2 = self.objects[self.collider_sorted[j + 1]].collider
                    if (collider1._z_index if collider1 else -100000000000) > (
                        collider2._z_index if collider2 else -100000000000
                    ):
                        self.collider_sorted[j], self.collider_sorted[j + 1] = (
                            self.collider_sorted[j + 1],
                            self.collider_sorted[j],
                        )
                    j += 1
                i += 1

    def __binsearch_z_index(self, game_object: GameObject) -> int:
        """Находит позицию объекта в массиве z_index_sorted

        :param game_object: Объект
        :type game_object: GameObject
        :return: Индекс объекта в массиве z_index_sorted
        :rtype: int
        """

        l = -1
        r = len(self.z_index_sorted)
        while r - l > 1:
            x = l + (r - l) // 2

            if self.objects[self.z_index_sorted[x]].z_index <= game_object.z_index:
                l = x
            else:
                r = x

        return r

    def __binsearch_collider(self, game_object: GameObject) -> int:
        """Находит позицию объекта в массиве collider_sorted

        :param game_object: Объект
        :type game_object: GameObject
        :return: Индекс объекта в массиве collider_sorted
        :rtype: int
        """

        l = -1
        r = len(self.collider_sorted)
        while r - l > 1:
            x = l + (r - l) // 2

            collider1 = self.objects[self.collider_sorted[x]].collider
            collider2 = game_object.collider
            if (collider1.z_index if collider1 else -100000000000) <= (
                collider2.z_index if collider2 else -100000000000
            ):
                l = x
            else:
                r = x

        return r

    def add(
        self,
        game_object: GameObject,
        do_copy: bool = True,
        do_awake: bool = True,
        do_start: bool = True,
    ) -> None:
        """Добавляет объект к списку объектов

        :param game_object: Объект
        :type game_object: GameObject
        :param do_copy: Копировать ли объекты
        :type do_copy: bool
        :param do_awake: Вызывать ли функцию awake у объекта
        :type do_awake: bool
        :param do_start: Вызывать ли функцию start у объекта
        :type do_start: bool
        """
        #print(game_object.name)
        r = self.__binsearch_z_index(game_object)
        rc = self.__binsearch_collider(game_object)

        self.objects.append(game_object if not do_copy else copy.deepcopy(game_object))
        self.z_index_sorted.insert(r, len(self.z_index_sorted))
        self.collider_sorted.insert(rc, len(self.collider_sorted))

        if not self.scene is None:
            if do_awake and self.scene.is_awakend:
                self.objects[-1].awake()
            if do_start and self.scene.is_started:
                self.objects[-1].start()
            self.objects[-1].object_list = self
            self.objects[-1].object_list_index = len(self.objects) - 1

    def get_by_id(self, object_id: int) -> GameObject | None:
        """Находит объект с указанным id

        :param object_id: id объекта
        :type object_id: int
        :return: Возвращает объект, если он найден, иначе возвращает None
        :rtype: GameObject | None
        """

        for obj in self.objects:
            if obj.id == object_id:
                return obj
        return None

    def get_first_by_name(self, name: str) -> GameObject | None:
        """Находит первый объект с указанным именем

        :param name: Имя объекта
        :type name: str
        :return: Возвращает объект, если он найден, иначе возвращает None
        :rtype: GameObject
        """

        for obj in self.objects:
            if obj.name == name:
                return obj
        return None

    def get_all_by_name(self, name: str) -> Self:
        """Находит все объекты с указанным именем

        :param name: Имя объекта
        :type name: str
        :return: Список объектов
        :rtype: list[GameObject]
        """

        return GameObjectList(
            [obj for obj in self.objects if obj.name == name], False, False
        )

    def get_first_by_tag(self, tag: str) -> GameObject | None:
        """Находит первый объект с указанным тегом

        :param tag: Тег объекта
        :type tag: str
        :return: Возвращает объект, если он найден, иначе возвращает None
        :rtype: GameObject
        """

        for obj in self.objects:
            if obj.check_tag(tag):
                return obj
        return None

    def get_all_by_tag(self, tag: str) -> Self:
        """Находит все объекты с указанным тегом

        :param tag: Тег объекта
        :type tag: str
        :return: Список объектов
        :rtype: list[GameObject]
        """

        return GameObjectList(
            [obj for obj in self.objects if obj.check_tag(tag)], False, False
        )

    def __remove_sorted(
        self, i: int, index_list: list[int], do_decrement: bool = True
    ) -> None:
        """Удаляет элемент в отсортированных массивах с индексом i в массиве объектов

        :param i: Индекс
        :type i: int
        :param index_list: Массив
        :type index_list: list[int]
        :param do_decrement: Уменьшать ли индексы, которые больше i. Нужно при удалении объектов
        :type do_decrement: bool
        """

        j = 0
        while j < len(index_list):
            if do_decrement and index_list[j] > i:
                index_list[j] -= 1
                j += 1
            elif index_list[j] == i:
                index_list.pop(j)
            else:
                j += 1

    def remove_by_id(self, object_id: int) -> None:
        """Удаляет из списка объектов объект с указанным id

        :param id: id объекта
        :type id: int
        """

        for i, obj in enumerate(self.objects):
            if obj.id == object_id:
                self.objects.pop(i)
                self.__remove_sorted(i, self.z_index_sorted)
                self.__remove_sorted(i, self.collider_sorted)
                return

    def remove_first_by_name(self, name: str) -> None:
        """Удаляет из списка объектов первый объект с указанным именем

        :param name: Имя объекта
        :type name: str
        """

        for i, obj in enumerate(self.objects):
            if obj.name == name:
                self.objects.pop(i)
                self.__remove_sorted(i, self.z_index_sorted)
                self.__remove_sorted(i, self.collider_sorted)
                return

    def remove_all_by_name(self, name: str) -> None:
        """Удаляет из списка объектов все объекты с указанным именем

        :param name: Имя объекта
        :type name: str
        """

        i = 0
        while i < len(self.objects):
            if self.objects[i].name == name:
                self.objects.pop(i)
                self.__remove_sorted(i, self.z_index_sorted)
                self.__remove_sorted(i, self.collider_sorted)
            else:
                i += 1

    def remove_first_by_tag(self, tag: str) -> None:
        """Удаляет из списка объектов первый объект с указанным тегом

        :param tag: Тег объекта
        :type tag: str
        """

        for i, obj in enumerate(self.objects):
            if obj.check_tag(tag):
                self.objects.pop(i)
                self.__remove_sorted(i, self.z_index_sorted)
                self.__remove_sorted(i, self.collider_sorted)
                return

    def remove_all_by_tag(self, tag: str) -> None:
        """Удаляет из списка объектов все объекты с указанным тегом

        :param tag: Тег объекта
        :type tag: str
        """

        i = 0
        while i < len(self.objects):
            if self.objects[i].check_tag(tag):
                self.objects.pop(i)
                self.__remove_sorted(i, self.z_index_sorted)
                self.__remove_sorted(i, self.collider_sorted)
            else:
                i += 1

    def change_z_index(self, i: int, value: int) -> None:
        """Изменяет значение z_index у указанного объекта

        :param i: Индекс объекта
        :type i: int
        :param value: Новое значение z_index
        :type value: int
        """

        self.objects[i]._z_index = value
        self.__remove_sorted(i, self.z_index_sorted, False)
        r = self.__binsearch_z_index(self.objects[i])
        self.z_index_sorted.insert(r, i)

    def change_collider_z_index(self, i: int, value: int) -> None:
        """Изменяет значение z_index у коллайдера указанного объекта

        :param i: Индекс объекта
        :type i: int
        :param value: Новое значение z_index коллайдера
        :type value: int
        """

        self.objects[i].collider._z_index = value
        self.__remove_sorted(i, self.collider_sorted, False)
        r = self.__binsearch_collider(self.objects[i])
        self.collider_sorted.insert(r, i)

    def __getitem__(self, index) -> GameObject:
        return self.objects[index]

    def __len__(self) -> int:
        return len(self.objects)

    def shuffle(self) -> None:
        '''перемешивает порядок объектов'''
        shuffle(self.objects)

class Scene:
    """Класс сцены. Хранит в себе камеру, список игровых объектов и список объектов интерфейса
    objects - объекты игрового поля (юниты, поле, здания, все объекты которые двигаются при движении камеры)
    uiobjects - объекты интерфейса (главное меню, инвентарь, текст, кнопки, все объекты которые остаются на месте при движении камеры)
    """

    def __init__(self, name: str = "scene", camera: Camera = Camera()):
        self.name: str = name
        self.camera: Camera = copy.deepcopy(camera)
        self.is_awakend: bool = False
        self.is_started: bool = False

        self.objects: GameObjectList = GameObjectList()
        self.objects.scene = self

        self.uiobjects: GameObjectList = GameObjectList()
        self.uiobjects.scene = self

    def start(self) -> None:
        """Функция, которая вызывается при загрузке сцены"""

        for obj in self.objects:
            if not obj.awakened:
                obj.awakened = True
                obj.awake()
        for uiobject in self.uiobjects:
            if not uiobject.awakened:
                uiobject.awakened = True
                uiobject.awake()

        self.is_awakend = True

        for obj in self.objects:
            if obj.is_active:
                obj.start()
        for uiobject in self.uiobjects:
            if uiobject.is_active:
                uiobject.start()

        self.is_started = True

    def end(self) -> None:
        """Функция, которая вызывается при отгрузке сцены"""

        for obj in self.objects:
            if obj.is_active:
                obj.end()
        for uiobject in self.uiobjects:
            if uiobject.is_active:
                uiobject.end()

        self.is_started = False

    def collision(self, object1: GameObject, object2: GameObject) -> None:
        """Проверяет коллизии и запускает функции коллизий объектов

        :param object1: Первый объект
        :type object1: GameObject
        :param object2: Второй объект
        :type object2: GameObject
        """

        is_collision = check_collision_force(object1.collider, object2.collider)
        #if object2.name == "rect" and object1.name == "projectile":
            #print("proj-to-rec", is_collision)
            #print(object1.collider.absolute_position, object1.collider.absolute_size)
            #print(object2.collider.absolute_position, object2.collider.absolute_size)
        if is_collision and not object2.id in object1.collizions:
            object1.collizions.add(object2.id)
            object1.on_collision_enter(object2)

        elif is_collision and object2.id in object1.collizions:
            object1.on_collision_stay(object2)

        elif not is_collision and object2.id in object1.collizions:
            object1.collizions.remove(object2.id)
            object1.on_collision_exit(object2)

    def hover(self, obj: GameObject, hovered: bool, cursor_pos: Vector2) -> None:
        if not obj.hovered and hovered:
            obj.hovered = True
            obj.on_hover_enter(cursor_pos)
        elif obj.hovered and hovered:
            obj.on_hover_stay(cursor_pos)
        elif obj.hovered and not hovered:
            obj.hovered = False
            obj.on_hover_exit(cursor_pos)

    def update(self) -> None:
        """Функция, которая вызывается каждый кадр сцены. Обновляет все объекты на сцене"""
        #for i, obj in enumerate(self.objects):
        #    if obj.name not in ["rect", "field", "camera", "camera mover", "tile image", "walker", "selection frame"]:
        #        print(obj.name)
        #        print(*obj.tags)
        self.objects.remove_all_by_tag("delete")
        self.uiobjects.remove_all_by_tag("delete")
        #for i, obj in enumerate(self.objects):
            #if obj.name not in ["rect", "field", "camera", "camera mover", "tile image", "walker", "selection frame"]:
                #print(obj.name, obj.is_active)
        for i, obj in enumerate(self.objects):
            if obj.is_active:
                #if obj.name not in ["rect", "field", "camera", "camera mover", "tile image", "walker"]: print(obj.name)
                obj.update()

        if FPSmanager().rare_tick():
            for i, obj in enumerate(self.objects.collider_sorted):

                if (
                    not self.objects[self.objects.collider_sorted[i]].collider is None
                    and self.objects[self.objects.collider_sorted[i]].is_active
                ):
                    j = i + 1
                    while (
                        j < len(self.objects.collider_sorted)
                        and self.objects[
                            self.objects.collider_sorted[j]
                        ].collider.z_index
                        == self.objects[
                            self.objects.collider_sorted[i]
                        ].collider.z_index
                    ):
                        if self.objects[self.objects.collider_sorted[j]].is_active:
                            #if self.objects[self.objects.collider_sorted[i]].name != "rect": print(self.objects[self.objects.collider_sorted[i]].name)
                            self.collision(
                                self.objects[self.objects.collider_sorted[i]],
                                self.objects[self.objects.collider_sorted[j]],
                            )
                            self.collision(
                                self.objects[self.objects.collider_sorted[j]],
                                self.objects[self.objects.collider_sorted[i]],
                            )

                        j += 1

        for uiobject in self.uiobjects:
            if uiobject.is_active:
                uiobject.update()

        cursor_screen_position = self.camera.get_mouse_position_screen()
        cursor_world_position = self.camera.get_mouse_position_world()
        hovered = True

        for i in reversed(self.uiobjects.z_index_sorted):
            if self.uiobjects[i].is_active and self.uiobjects[i].in_bound(
                cursor_screen_position
            ):
                self.hover(self.uiobjects[i], hovered, cursor_screen_position)
                if hovered and not self.uiobjects[i].check_tag("no-hover"):
                    hovered = False
            elif self.uiobjects[i].is_active:
                self.hover(self.uiobjects[i], False, cursor_screen_position)

        for i in reversed(self.objects.z_index_sorted):
            if self.objects[i].is_active and self.objects[i].in_bound(
                cursor_world_position
            ):
                self.hover(self.objects[i], hovered, cursor_world_position)
                if hovered and not self.objects[i].check_tag("no-hover"):
                    hovered = False
            elif self.objects[i].is_active:
                self.hover(self.objects[i], False, cursor_world_position)

    def draw(self) -> None:
        """Функция, которая вызывается каждый кадр сцены. Отрисовывает сцену"""

        if self.camera.is_active:
            for i in self.objects.z_index_sorted:
                if self.objects[i].is_active and self.camera.check_object(
                    self.objects[i]
                ):
                    self.camera.draw_gameobject(self.objects[i])

            for i in self.uiobjects.z_index_sorted:
                if self.uiobjects[i].is_active:
                    self.camera.draw_uiobject(self.uiobjects[i])


class SceneManager:
    """Класс-singleton для работы со сценами. Получить экземпляр можно через "SceneManager()"
    Поддерживает добавление, удаление и переключение сцен.
    scenes - список сцен
    current_scene - текущая сцена"""

    __instance: Self | None = None

    def __new__(cls, scenes: list[Scene] = None) -> Self:
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
            cls.__instance.scenes = [] if scenes is None else scenes
            cls.__instance.current_scene = None
        return cls.__instance

    def __init__(self):
        self.scenes: list[Scene]
        self.current_scene: Scene | None

    def add_scene(self, scene: Scene) -> None:
        """Добавить сцену

        :param scene: Сцена
        :type scene: Scene
        """

        self.scenes.append(scene)

    def remove_scene(self, name: str) -> None:
        """Удалить сцену

        :param name: Название сцены
        :type name: str
        """

        for i, obj in enumerate(self.scenes):
            if obj.name == name:
                self.scenes.pop(i)
                return

        raise ValueError(f'Нет сцены с названием "{name}"')

    def change_scene(self, name: str) -> None:
        """Сменить текущую сцену

        :param name: Название сцены
        :type name: str
        """

        for scene in self.scenes:
            if scene.name == name:
                if not self.current_scene is None:
                    self.current_scene.end()
                self.current_scene = scene
                self.current_scene.start()
                return

        raise ValueError(f'Нет сцены с названием "{name}"')
