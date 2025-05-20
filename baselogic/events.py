"""̶б̶е̶с̶п̶о̶л̶е̶з̶н̶ы̶й̶  Модуль для работы с событиями,̶ ̶к̶о̶т̶о̶р̶ы̶й̶ ̶я̶ ̶н̶а̶п̶и̶с̶а̶л̶ ̶п̶о̶ ̶п̶р̶и̶к̶о̶л̶у̶,̶ ̶к̶о̶г̶д̶а̶ ̶р̶а̶з̶б̶и̶р̶а̶л̶с̶я̶ ̶с̶ ̶д̶е̶к̶о̶р̶а̶т̶о̶р̶а̶м̶и̶"""

from functools import wraps
from typing import Self


class EventFunction:
    """Костыль, чтобы получить методы класса, а не функции класса"""

    def __init__(self, function):
        self.function = function
        self.self = None

    def __call__(self, *args, **kwds):
        return self.function(self.self, *args, **kwds)


class Event:
    """Класс события. Хранит в себе все функции, которые привязанны к этому собылию"""

    def __init__(self):
        self.__funcs = []

    def add_function(self, function, *args) -> None:
        """Добавить функцию к событию

        :param function: Функция
        :type function: function
        """
        self.__funcs.append((function, args))

    def activate(self, *args, **kwargs) -> None:
        """Вызвать все функции, привязанные к данному событию, с аргументами args и kwargs"""
        for function in self.__funcs:
            function[0](*function[1], *args, **kwargs)


class EventManager:
    """Класс-singleton для обработки событий"""

    __instance: Self = None

    def __new__(cls, *args):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
        return cls.__instance

    def __init__(self, *args):
        if len(args) > 0:
            if not args[0].__name__ in self.__dict__:
                self.__dict__[args[0].__name__] = Event()
            self.__dict__[args[0].__name__].add_function(args[0], *args[1:])


def use_events(cls):
    """Декоратор для класса, который использует медоты, привязанные к событиям

    :return: Класс, который может использовать события
    :rtype: class
    """
    init = cls.__init__

    @wraps(cls.__init__)
    def wrapper(self, *args, **kwargs):
        init(self, *args, **kwargs)
        for _, val in cls.__dict__.items():
            if isinstance(val, EventFunction):
                EventManager(val.function, self)
                val.self = self

    cls.__init__ = wrapper
    return cls


def event(function) -> EventFunction:
    """Декоратор, привязывает функцию к событию с тем же названием

    :param function: Метод/функция, которая называется также, как и событие,
    к которому нужно её привязать
    :type function: function
    :return: Функция, привязанная к событию, или класс EventFunction, если передан метод класса
    :rtype: function | EventFunction
    """
    if len(function.__qualname__.split(".")) > 1:
        return EventFunction(function)
    EventManager(function)
    return function
