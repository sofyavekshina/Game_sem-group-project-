"""Модуль с классами для работы со сценами"""

import copy
import pyray
from baselogic.objects import Camera, GameObject

class GameObjectList:
    def __init__(self, objects: list[GameObject] = []):
        self.objects: list[GameObject] = copy.deepcopy(objects)
    
    def add(self, object: GameObject) -> None:
        """Добавляет объект к списку объектов

        :param object: Объект
        :type object: GameObject
        """

        self.objects.append(copy.deepcopy(object))
    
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
            object.start()
        for uiobject in self.uiobject_list.objects:
            uiobject.start()
    
    def end(self) -> None:
        """Функция, которая вызывается при отгрузке сцены
        """

        for object in self.object_list.objects:
            object.end()
        for uiobject in self.uiobject_list.objects:
            uiobject.end()
    
    def update(self) -> None:
        """Функция, которая вызывается каждый кадр сцены
        """