"""Модуль с классами для работы со сценами"""

import copy
from typing import Any, Self
import pyray
from baselogic.math import Vector2
from baselogic.objects import Camera, GameObject, check_collision_objects

class GameObjectList:
    def __init__(self, objects: list[GameObject] = [], do_copy: bool = True, do_sort: bool = True, scene: Any | None = None):
        self.objects: list[GameObject] = objects if do_copy == False else copy.deepcopy(objects)
        self.z_index_sorted: list[int] = list(range(0, len(objects)))
        self.collider_sorted: list[int] = list(range(0, len(objects)))
        self.scene: Scene | None = scene

        if not self.scene is None:
            for i in range(len(self.objects)):
                self.objects[i].object_list = self
                self.objects[i].object_list_index = i

        if do_sort:
            i = 0
            while i < len(objects):
                j = 0
                while j + 1 < len(objects) - i:
                    if self.objects[self.z_index_sorted[j]]._z_index > self.objects[self.z_index_sorted[j + 1]]._z_index:
                        self.z_index_sorted[j], self.z_index_sorted[j + 1] = self.z_index_sorted[j + 1], self.z_index_sorted[j]
                    j += 1
                i += 1

            i = 0
            while i < len(objects):
                j = 0
                while j + 1 < len(objects) - i:
                    collider1 = self.objects[self.collider_sorted[j]].collider
                    collider2 = self.objects[self.collider_sorted[j + 1]].collider
                    if collider1._z_index if collider1 else -100000000000 > collider2._z_index if collider2 else -100000000000:
                        self.collider_sorted[j], self.collider_sorted[j + 1] = self.collider_sorted[j + 1], self.collider_sorted[j]
                    j += 1
                i += 1
    
    def __binsearch_z_index(self, object: GameObject) -> int:
        """Находит позицию объекта в массиве z_index_sorted

        :param object: Объект
        :type object: GameObject
        :return: Индекс объекта в массиве z_index_sorted
        :rtype: int
        """

        l = -1; r = len(self.z_index_sorted)
        while (r - l > 1):
            x = l + (r - l) // 2

            if self.objects[self.z_index_sorted[x]]._z_index <= object._z_index:
                l = x
            else:
                r = x
        
        return r
    
    def __binsearch_collider(self, object: GameObject) -> int:
        """Находит позицию объекта в массиве collider_sorted

        :param object: Объект
        :type object: GameObject
        :return: Индекс объекта в массиве collider_sorted
        :rtype: int
        """

        l = -1; r = len(self.collider_sorted)
        while (r - l > 1):
            x = l + (r - l) // 2

            collider1 = self.objects[self.collider_sorted[x]].collider
            collider2 = object.collider
            if (collider1._z_index if collider1 else -100000000000) <= (collider2._z_index if collider2 else -100000000000):
                l = x
            else:
                r = x
        
        return r
    
    def add(self, object: GameObject, do_copy: bool = True) -> None:
        """Добавляет объект к списку объектов

        :param object: Объект
        :type object: GameObject
        :param do_copy: Копировать ли объекты
        :type do_copy: bool
        """
        
        r = self.__binsearch_z_index(object)
        rc = self.__binsearch_collider(object)

        self.objects.append(object if do_copy == False else copy.deepcopy(object))
        self.z_index_sorted.insert(r, len(self.z_index_sorted))
        self.collider_sorted.insert(rc, len(self.collider_sorted))

        if not self.scene is None:
            self.objects[-1].object_list = self
            self.objects[-1].object_list_index = len(self.objects) - 1
    
    def get_by_id(self, id: int) -> GameObject | None:
        """Находит объект с указанным id

        :param id: id объекта
        :type id: int
        :return: Возвращает объект, если он найден, иначе возвращает None
        :rtype: GameObject | None
        """

        for object in self.objects:
            if object.id == id:
                return object
    
    def get_by_id(self, id: int) -> GameObject | None:
        """Находит объект с указанным id

        :param id: id объекта
        :type id: int
        :return: Возвращает объект, если он найден, иначе возвращает None
        :rtype: GameObject | None
        """

        for object in self.objects:
            if object.id == id:
                return object
    
    def get_first_by_name(self, name: str) -> GameObject | None:
        """Находит первый объект с указанным именем

        :param name: Имя объекта
        :type name: str
        :return: Возвращает объект, если он найден, иначе возвращает None
        :rtype: GameObject
        """

        for object in self.objects:
            if object.name == name:
                return object
    
    def get_all_by_name(self, name: str) -> Self:
        """Находит все объекты с указанным именем

        :param name: Имя объекта
        :type name: str
        :return: Список объектов
        :rtype: list[GameObject]
        """

        return GameObjectList([object for object in self.objects if object.name == name], False, False)
    
    def get_first_by_tag(self, tag: str) -> GameObject | None:
        """Находит первый объект с указанным тегом

        :param tag: Тег объекта
        :type tag: str
        :return: Возвращает объект, если он найден, иначе возвращает None
        :rtype: GameObject
        """

        for object in self.objects:
            if tag in object.tags:
                return object
    
    def get_all_by_tag(self, tag: str) -> Self:
        """Находит все объекты с указанным тегом

        :param tag: Тег объекта
        :type tag: str
        :return: Список объектов
        :rtype: list[GameObject]
        """

        return GameObjectList([object for object in self.objects if tag in object.tags], False, False)

    def __remove_sorted(self, i: int, index_list: list[int], do_decrement: bool = True) -> None:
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
            if index_list[j] == i:
                index_list.pop(j)
            else:
                j += 1

    def remove_by_id(self, id: int) -> None:
        """Удаляет из списка объектов объект с указанным id

        :param id: id объекта
        :type id: int
        """

        for i in range(len(self.objects)):
            if self.objects[i].id == id:
                self.objects.pop(i)
                self.__remove_sorted(i, self.z_index_sorted)
                self.__remove_sorted(i, self.collider_sorted)
                return
    
    def remove_by_id(self, id: int) -> None:
        """Удаляет из списка объектов объект с указанным id

        :param id: id объекта
        :type id: int
        """

        for i in range(len(self.objects)):
            if self.objects[i].id == id:
                self.objects.pop(i)
                return
    
    def remove_first_by_name(self, name: str) -> None:
        """Удаляет из списка объектов первый объект с указанным именем

        :param name: Имя объекта
        :type name: str
        """

        for i in range(len(self.objects)):
            if self.objects[i].name == name:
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
        
        for i in range(len(self.objects)):
            if tag in self.objects[i].tags:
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
            if tag in self.objects[i].tags:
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


class Scene:
    def __init__(self, name: str = "scene", camera: Camera = Camera(), objects: GameObjectList = GameObjectList(), uiobjects: GameObjectList = GameObjectList()):
        self.name: str = name
        self.camera = copy.deepcopy(camera)

        self.object_list: GameObjectList = copy.deepcopy(objects)
        self.object_list.scene = self

        self.uiobject_list: GameObjectList = copy.deepcopy(uiobjects)
        self.uiobject_list.scene = self
    
    def start(self) -> None:
        """Функция, которая вызывается при загрузке сцены
        """

        for object in self.object_list.objects:
            if object.awakened == False:
                object.awakened = True
                object.awake()
        for uiobject in self.uiobject_list.objects:
            if uiobject.awakened == False:
                uiobject.awakened = True
                uiobject.awake()

        for object in self.object_list.objects:
            if object.is_active:
                object.start()
        for uiobject in self.uiobject_list.objects:
            if uiobject.is_active:
                uiobject.start()
    
    def end(self) -> None:
        """Функция, которая вызывается при отгрузке сцены
        """

        for object in self.object_list.objects:
            if object.is_active:
                object.end()
        for uiobject in self.uiobject_list.objects:
            if object.is_active:
                uiobject.end()
    
    def collizion(self, object1: GameObject, object2: GameObject) -> None:
        is_collision = check_collision_objects(object1, object2)

        if is_collision and not object2.id in object1.collizions:
            object1.collizions.add(object2.id)
            object1.on_collision_enter(object2)

        elif is_collision and object2.id in object1.collizions:
            object1.on_collision_stay(object2)

        elif not is_collision and object2.id in object1.collizions:
            object1.collizions.remove(object2.id)
            object1.on_collision_exit(object2)
    
    def update(self) -> None:
        """Функция, которая вызывается каждый кадр сцены. Обновляет все объекты на сцене
        """

        for i in range(len(self.object_list.objects)):
            if self.object_list.objects[i].is_active:
                self.object_list.objects[i].update()
        
        for i in range(len(self.object_list.collider_sorted)):

<<<<<<< HEAD
                for j in range(len(self.object_list.objects)):
                    if i != j:
                        is_collision = check_collision_objects(self.object_list.objects[i], self.object_list.objects[j])

                        if is_collision and not self.object_list.objects[j].id in self.object_list.objects[i].collizions:
                            self.object_list.objects[i].collizions.add(self.object_list.objects[j].id)
                            self.object_list.objects[i].on_collision_enter(self.object_list.objects[j])

                        elif is_collision and self.object_list.objects[j].id in self.object_list.objects[i].collizions:
                            self.object_list.objects[i].on_collision_stay(self.object_list.objects[j])

                        elif not is_collision and self.object_list.objects[j].id in self.object_list.objects[i].collizions:
                            self.object_list.objects[i].collizions.remove(self.object_list.objects[j].id)
                            self.object_list.objects[i].on_collision_exit(self.object_list.objects[j])
=======
            if not self.object_list.objects[self.object_list.collider_sorted[i]].collider is None:
                j = i + 1
                while j < len(self.object_list.collider_sorted) and self.object_list.objects[self.object_list.collider_sorted[j]].collider.z_index == self.object_list.objects[self.object_list.collider_sorted[i]].collider.z_index:

                    self.collizion(self.object_list.objects[self.object_list.collider_sorted[i]], self.object_list.objects[self.object_list.collider_sorted[j]])
                    self.collizion(self.object_list.objects[self.object_list.collider_sorted[j]], self.object_list.objects[self.object_list.collider_sorted[i]])

                    j += 1
>>>>>>> feature/field
        
        for uiobject in self.uiobject_list.objects:
            if uiobject.is_active:
                uiobject.update()

        i = 0
        while i < len(self.object_list.objects):
            if self.object_list.objects[i].check_tag("delete"):
                self.object_list.objects.pop(i)
            else:
                i += 1

        i = 0
        while i < len(self.uiobject_list.objects):
            if self.uiobject_list.objects[i].check_tag("delete"):
                self.uiobject_list.objects.pop(i)
            else:
                i += 1

        i = 0
        while i < len(self.object_list.objects):
            if self.object_list.objects[i].check_tag("delete"):
                self.object_list.objects.pop(i)
            else:
                i += 1

        i = 0
        while i < len(self.uiobject_list.objects):
            if self.uiobject_list.objects[i].check_tag("delete"):
                self.uiobject_list.objects.pop(i)
            else:
                i += 1

        cursor_screen_position = Vector2(pyray.get_mouse_position().x, pyray.get_mouse_position().y)
        cursor_world_position = self.camera.screen_to_world_point(cursor_screen_position)
        
        for i in range(len(self.uiobject_list.objects) - 1, -1, -1):
            if self.uiobject_list.objects[i].is_active and self.uiobject_list.objects[i].in_bound(cursor_screen_position):
                self.uiobject_list.objects[i].on_hover(copy.copy(cursor_screen_position))
                if not self.uiobject_list.objects[i].check_tag("no-hover"):
                    return
        
        for i in range(len(self.object_list.objects) - 1, -1, -1):
            if self.object_list.objects[i].is_active and self.object_list.objects[i].in_bound(cursor_world_position):
                self.object_list.objects[i].on_hover(copy.copy(cursor_world_position))
                if not self.object_list.objects[i].check_tag("no-hover"):
                    return
    
    def draw(self) -> None:
        """Функция, которая вызывается каждый кадр сцены. Отрисовывает сцену
        """

        for index in self.object_list.z_index_sorted:
            if self.object_list.objects[index].is_active and self.camera.check_object(self.object_list.objects[index]):
                self.camera.draw_gameobject(self.object_list.objects[index])
        
        for index in self.uiobject_list.z_index_sorted:
            if self.uiobject_list.objects[index].is_active:
                self.camera.draw_uiobject(self.uiobject_list.objects[index])


class SceneManager:
    __instance: Self | None = None

    def __new__(cls, scenes: list[Scene] = []) -> Self:
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
            cls.__instance.scenes = copy.deepcopy(scenes)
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

        self.scenes.append(copy.deepcopy(scene))
    
    def remove_scene(self, name: str) -> None:
        """Удалить сцену

        :param name: Название сцены
        :type name: str
        """

        for i in range(len(self.scenes)):
            if self.scenes[i].name == name:
                self.scenes.pop(i)
                return
        
        raise ValueError(f"Нет сцены с названием \"{name}\"")
    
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
        
        raise ValueError(f"Нет сцены с названием \"{name}\"")