"""Модуль с классами для работы с FPS"""

import time
from typing import Self


class FPSmanager:
    """Класс-singleton для работы с кадрами. Получить экземпляр можно через "FPSmanager()"
    rare_event_frames - раз в сколько кадров будут обрабатываться долгие события (Например, проверка коллизий)
    """

    __instance: Self | None = None

    def __new__(cls) -> Self:
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
            cls.__instance.__fps = 60
            cls.__instance.__last_frame_time = time.time()
            cls.__instance.__deltatime = 1 / 60
            cls.__instance.__frames_passed = 0
            cls.__instance.__frames_passed_second = 0
            cls.__instance.rare_event_frames = 5
        return cls.__instance

    def __init__(self) -> None:
        self.__fps: int
        self.__last_frame_time: float
        self.__deltatime: float
        self.__frames_passed: int
        self.__frames_passed_second: int
        self.rare_event_frames: int

    def set_fps(self, fps: int) -> None:
        """Устанавливает значение fps

        :param fps: Новое значение fps
        :type fps: int
        """

        self.__fps = fps
        self.__last_frame_time = time.time()

    def get_fps(self) -> int:
        """Возвращает текущее значение fps

        :return: Текущее значение fps
        :rtype: int
        """

        return self.__fps

    def get_deltatime(self) -> float:
        """Возвращает время, прошедшее с предыдущего кадра

        :return: Время, прошедшее с предыдущего кадра
        :rtype: float
        """

        return self.__deltatime

    def get_frame(self) -> int:
        """Возвращает кол-во кадров, прошедших с запуска программы

        :return: Кол-во кадров
        :rtype: int
        """

        return self.__frames_passed

    def get_second_frame(self) -> int:
        """Возвращает кол-во кадров, прошедших с начала этой секунды

        :return: Кол-во кадров
        :rtype: int
        """

        return self.__frames_passed_second

    def tick(self) -> bool:
        """Попытка выполнить следующий кадр

        :return: True, если можно выполнять новый кард, иначе False
        :rtype: bool
        """

        if time.time() - self.__last_frame_time >= 1 / self.__fps:
            self.__frames_passed += 1
            self.__frames_passed_second += (
                -self.__fps + 1 if self.__frames_passed_second == self.__fps else 1
            )
            self.__deltatime = time.time() - self.__last_frame_time
            self.__last_frame_time = time.time()
            return True
        return False

    def rare_tick(self) -> bool:
        """Попытка выполнить событие, которое занимает много времени.
        Выполняется раз в FPSmanager().rare_event_frames кадров

        :return: True, если можно выполнять событие, иначе False
        :rtype: bool
        """

        return self.__frames_passed % self.rare_event_frames == 0
