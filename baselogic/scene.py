"""Модуль с классами для работы со сценами"""

from bisect import bisect_right
import copy
from typing import Self
import pyray
from baselogic.objects import Camera, GameObject, check_collision_objects

class GameObjectList:
    def __init__(self, objects: list[GameObject] = []):
        self.objects: list[GameObject] = copy.deepcopy(objects)
        self.objects.sort()
    
    def add(self, object: GameObject) -> None:
        """Добавляет объект к списку объектов

        :param object: Объект
        :type object: GameObject
        """

        pos = bisect_right(self.objects, object)
        self.objects.insert(pos, copy.deepcopy(object))
    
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
    
    def get_all_by_name(self, name: str) -> list[GameObject]:
        """Находит все объекты с указанным именем

        :param name: Имя объекта
        :type name: str
        :return: Список объектов
        :rtype: list[GameObject]
        """

        return [object for object in self.objects if object.name == name]
    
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
    
    def get_all_by_tag(self, tag: str) -> list[GameObject]:
        """Находит все объекты с указанным тегом

        :param tag: Тег объекта
        :type tag: str
        :return: Список объектов
        :rtype: list[GameObject]
        """

        return [object for object in self.objects if tag in object.tags]
    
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
                    if i != j and check_collision_objects(self.object_list.objects[i], self.object_list.objects[j]):
                        self.object_list.objects[i].on_collision(self.object_list.objects[j])
        
        for uiobject in self.uiobject_list.objects:
            if uiobject.is_active:
                uiobject.update()
    
    def draw(self) -> None:
        """Функция, которая вызывается каждый кадр сцены. Отрисовывает сцену
        """

        for object in self.object_list.objects:
            if object.is_active:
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