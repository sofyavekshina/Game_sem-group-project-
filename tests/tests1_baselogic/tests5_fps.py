"""Тестирование файла fps.py"""

import unittest
import time

from baselogic.fps import *
from unittest.mock import patch


class TestsFPSManager(unittest.TestCase):
    """Тестирование класса FPSManager"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""

        self.object: FPSmanager = FPSmanager()

    def test01__init__(self):
        """Тестирование метода __init__"""

        self.assertTrue(
            self.object._FPSmanager__fps == 60
            and abs(self.object._FPSmanager__last_frame_time - time.time()) < 5
            and self.object._FPSmanager__deltatime == 1 / 60
            and self.object._FPSmanager__frames_passed == 0
            and self.object._FPSmanager__frames_passed_second == 0,
            "Неправильный ответ на тесте 1, в методе __init__ (FPSmanager)",
        )

    def test02__init__(self):
        """Тестирование метода __init__"""

        manager: FPSmanager = FPSmanager()
        manager._FPSmanager__fps = 30
        self.assertTrue(
            self.object._FPSmanager__fps == 30
            and abs(self.object._FPSmanager__last_frame_time - time.time()) < 5
            and self.object._FPSmanager__deltatime == 1 / 60
            and self.object._FPSmanager__frames_passed == 0
            and self.object._FPSmanager__frames_passed_second == 0,
            "Неправильный ответ на тесте 2, в методе __init__ (FPSmanager)",
        )

    def test03_set_fps(self):
        """Тестирование метода set_fps"""

        self.object.set_fps(30)
        self.assertTrue(
            self.object._FPSmanager__fps == 30,
            "Неправильный ответ на тесте 3, в методе set_fps (FPSmanager)",
        )

    def test04_set_fps(self):
        """Тестирование метода set_fps"""

        self.object.set_fps(30)
        self.object.set_fps(60)
        self.assertTrue(
            self.object._FPSmanager__fps == 60,
            "Неправильный ответ на тесте 4, в методе set_fps (FPSmanager)",
        )

    def test05_get_fps(self):
        """Тестирование метода get_fps"""

        self.object.set_fps(30)
        self.assertTrue(
            self.object.get_fps() == 30,
            "Неправильный ответ на тесте 5, в методе get_fps (FPSmanager)",
        )

    def test06_get_fps(self):
        """Тестирование метода get_fps"""

        self.object.set_fps(30)
        self.object.set_fps(60)
        self.assertTrue(
            self.object.get_fps() == 60,
            "Неправильный ответ на тесте 6, в методе get_fps (FPSmanager)",
        )

    def test07_get_deltatime(self):
        """Тестирование метода get_deltatime"""

        self.assertTrue(
            self.object.get_deltatime() == 1 / 60,
            "Неправильный ответ на тесте 7, в методе get_deltatime (FPSmanager)",
        )

    def test08_get_deltatime(self):
        """Тестирование метода get_deltatime"""

        self.object._FPSmanager__deltatime = 60
        self.assertTrue(
            self.object.get_deltatime() == 60,
            "Неправильный ответ на тесте 8, в методе get_deltatime (FPSmanager)",
        )

    def test09_get_frame(self):
        """Тестирование метода get_frame"""

        self.assertTrue(
            self.object.get_frame() == 0,
            "Неправильный ответ на тесте 9, в методе get_frame (FPSmanager)",
        )

    def test10_get_frame(self):
        """Тестирование метода get_frame"""

        self.object._FPSmanager__frames_passed = 60
        self.assertTrue(
            self.object.get_frame() == 60,
            "Неправильный ответ на тесте 10, в методе get_frame (FPSmanager)",
        )

    def test11_get_second_frame(self):
        """Тестирование метода get_second_frame"""

        self.assertTrue(
            self.object.get_second_frame() == 0,
            "Неправильный ответ на тесте 11, в методе get_second_frame (FPSmanager)",
        )

    def test12_get_second_frame(self):
        """Тестирование метода get_second_frame"""

        self.object._FPSmanager__frames_passed_second = 60
        self.assertTrue(
            self.object.get_second_frame() == 60,
            "Неправильный ответ на тесте 12, в методе get_second_frame (FPSmanager)",
        )

    @patch("time.time")
    def test13_tick(self, mock_time):
        """Тестирование метода tick"""

        mock_time.return_value = -1
        self.assertTrue(
            not self.object.tick(),
            "Неправильный ответ на тесте 13, в методе tick (FPSmanager)",
        )

    @patch("time.time")
    def test14_tick(self, mock_time):
        """Тестирование метода tick"""

        mock_time.return_value = 1
        self.object._FPSmanager__last_frame_time = -1
        self.assertTrue(
            self.object.tick()
            and self.object.get_frame() == 61
            and self.object.get_second_frame() == 1
            and self.object.get_deltatime() == 2
            and self.object._FPSmanager__last_frame_time == 1,
            "Неправильный ответ на тесте 14, в методе tick (FPSmanager)",
        )


if __name__ == "__main__":
    unittest.main()
