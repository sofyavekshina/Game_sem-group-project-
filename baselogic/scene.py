"""Модуль с классами для работы со сценами"""

from bisect import bisect_right
import copy
from typing import Self
import pyray
from baselogic.math import Vector2
from baselogic.objects import Camera, GameObject, check_collision_objects

class GameObjectList:
    def __init__(self, objects: list[GameObject] = [], do_copy: bool = True):
        self.objects: list[GameObject] = objects if do_copy == False else copy.deepcopy(objects)
        self.z_index_changes: set[tuple[int]] = set()
        self.z_index_changes_indexes: set[int] = set()
        self.objects.sort()
    
    def add(self, object: GameObject, do_copy: bool = True) -> None:
        """Добавляет объект к списку объектов

        :param object: Объект
        :type object: GameObject
        """

        pos = bisect_right(self.objects, object)
        self.objects.insert(pos, object if do_copy == False else copy.deepcopy(object))
    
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

        return GameObjectList([object for object in self.objects if object.name == name], False)
    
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

        return GameObjectList([object for object in self.objects if tag in object.tags], False)
    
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
                i -= 1
            i += 1
    
    def remove_first_by_tag(self, tag: str) -> None:
        """Удаляет из списка объектов первый объект с указанным тегом

        :param tag: Тег объекта
        :type tag: str
        """
        
        for i in range(len(self.objects)):
            if tag in self.objects[i].tags:
                self.objects.pop(i)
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
                i -= 1
            i += 1
    
    def change_z_index(self, name: str, z_index: int) -> None:
        """Изменяет значение z_index у указанного объекта

        :param name: Имя объекта
        :type name: str
        :param z_index: Новое значение z_index
        :type z_index: int
        """

        for i in range(len(self.objects)):
            if self.objects[i].name == name:
                if not i in self.z_index_changes_indexes:
                    self.z_index_changes.add((i, z_index))
                    self.z_index_changes_indexes.add(i)
                return
    
    def apply_z_index_changes(self) -> None:
        """Изменяет список объектов под изменившиеся значения z_index
        """

        objs = []
        counter = 0

        for i, val in self.z_index_changes:
            object = self.objects.pop(i - counter)
            object.z_index = val
            objs.append(object)
            counter += 1
        
        for object in objs:
            self.add(object, False)
        
        self.z_index_changes = set()
        self.z_index_changes_indexes = set()


class Scene:
    def __init__(self, name: str = "scene", camera: Camera = Camera(), objects: GameObjectList = GameObjectList(), uiobjects: GameObjectList = GameObjectList()):
        self.name: str = name
        self.camera = copy.deepcopy(camera)
        self.object_list: GameObjectList = copy.deepcopy(objects)
        self.uiobject_list: GameObjectList = copy.deepcopy(uiobjects)
    
    def start(self) -> None:
        """Функция, которая вызывается при загрузке сцены
        """

        for object in self.object_list.objects:
            if object.is_active:
                object.start()
        for uiobject in self.uiobject_list.objects:
            if object.is_active:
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
    
    def update(self) -> None:
        """Функция, которая вызывается каждый кадр сцены. Обновляет все объекты на сцене
        """

        for i in range(len(self.object_list.objects)):
            if self.object_list.objects[i].is_active:
                self.object_list.objects[i].update()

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
        
        for uiobject in self.uiobject_list.objects:
            if uiobject.is_active:
                uiobject.update()
        
        self.object_list.apply_z_index_changes()
        self.uiobject_list.apply_z_index_changes()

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

        for object in self.object_list.objects:
            if object.is_active and self.camera.check_object(object):
                self.camera.draw_gameobject(object)
        
        for uiobject in self.uiobject_list.objects:
            if uiobject.is_active:
                self.camera.draw_uiobject(uiobject)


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