"""Тестирование файла fonts.py"""

import unittest
from unittest.mock import patch

import pyray

from managers.fonts import FontManager, FontSizeCollection


class Tests1FontSizeCollection(unittest.TestCase):
    """Тестирование класса FontSizeCollection"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""

        pyray.set_trace_log_level(pyray.LOG_NONE)
        pyray.init_window(10, 10, "test window")
        self.object: FontSizeCollection = FontSizeCollection()

    def tearDown(self):
        """Код, выполняемый после каждого теста"""

        pyray.close_window()

    def test01__init__(self):
        """Тестирование метода __init__"""

        self.object = FontSizeCollection()
        self.assertTrue(
            self.object._FontSizeCollection__fonts == {},
            "Неправильный ответ на тесте 1, в методе __init__ (FontSizeCollection)",
        )

    def test02__init__(self):
        """Тестирование метода __init__"""

        font: pyray.Font = pyray.load_font_ex(r"tests\ascii.png", 10, None, 0)
        self.object = FontSizeCollection({10: font})
        self.assertTrue(
            self.object._FontSizeCollection__fonts == {10: font},
            "Неправильный ответ на тесте 2, в методе __init__ (FontSizeCollection)",
        )

    @patch("pyray.unload_font")
    def test03__del__(self, mock_unload_font):
        """Тестирование метода __del__"""

        self.object = FontSizeCollection()
        del self.object
        mock_unload_font.assert_not_called()
        self.assertFalse(
            hasattr(self, "object"),
            "Неправильный ответ на тесте 3, в методе __del__ (FontSizeCollection)",
        )

    @patch("pyray.unload_font")
    def test04__del__(self, mock_unload_font):
        """Тестирование метода __del__"""

        font: pyray.Font = pyray.load_font_ex(r"tests\ascii.png", 10, None, 0)
        self.object = FontSizeCollection({10: font})
        del self.object
        mock_unload_font.assert_called_once()
        self.assertFalse(
            hasattr(self, "object"),
            "Неправильный ответ на тесте 4, в методе __del__ (FontSizeCollection)",
        )

    def test05_load(self):
        """Тестирование метода load"""

        self.object.load(r"tests\ascii.png", 10)
        self.assertTrue(
            self.object._FontSizeCollection__fonts[10] is not None,
            "Неправильный ответ на тесте 5, в методе load (FontSizeCollection)",
        )

    def test06_load(self):
        """Тестирование метода load"""

        self.object.load(r"tests\ascii.png", 10)
        self.object.load(r"tests\ascii.png", 10)
        self.assertTrue(
            self.object._FontSizeCollection__fonts[10] is not None,
            "Неправильный ответ на тесте 6, в методе load (FontSizeCollection)",
        )

    def test07__getitem__(self):
        """Тестирование метода __getitem__"""

        self.object.load(r"tests\ascii.png", 10)
        self.assertTrue(
            self.object[10] is not None,
            "Неправильный ответ на тесте 7, в методе __getitem__ (FontSizeCollection)",
        )

    def test08__getitem__(self):
        """Тестирование метода __getitem__"""

        self.object.load(r"tests\ascii.png", 10)
        self.object.load(r"tests\ascii.png", 10)
        self.assertTrue(
            self.object[10] is not None,
            "Неправильный ответ на тесте 8, в методе __getitem__ (FontSizeCollection)",
        )

    def test09__setitem__(self):
        """Тестирование метода __setitem__"""

        font: pyray.Font = pyray.load_font_ex(r"tests\ascii.png", 10, None, 0)
        self.object[10] = font
        self.assertTrue(
            self.object[10] is not None,
            "Неправильный ответ на тесте 9, в методе __setitem__ (FontSizeCollection)",
        )

    def test10__setitem__(self):
        """Тестирование метода __setitem__"""

        font: pyray.Font = pyray.load_font_ex(r"tests\ascii.png", 10, None, 0)
        self.object[10] = font
        self.object[10] = font
        self.assertTrue(
            self.object[10] is not None,
            "Неправильный ответ на тесте 10, в методе __setitem__ (FontSizeCollection)",
        )

    def test11__contains__(self):
        """Тестирование метода __contains__"""

        self.assertFalse(
            10 in self.object,
            "Неправильный ответ на тесте 11, в методе __contains__ (FontSizeCollection)",
        )

    def test12__contains__(self):
        """Тестирование метода __contains__"""

        font: pyray.Font = pyray.load_font_ex(r"tests\ascii.png", 10, None, 0)
        self.object[10] = font
        self.assertTrue(
            10 in self.object,
            "Неправильный ответ на тесте 12, в методе __contains__ (FontSizeCollection)",
        )


class Tests2FontManager(unittest.TestCase):
    """Тестирование класса Vector2"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""

        pyray.set_trace_log_level(pyray.LOG_NONE)
        pyray.init_window(10, 10, "test window")
        self.object: FontManager = FontManager()
        self.object._FontManager__fonts = {}

    def tearDown(self):
        """Код, выполняемый после каждого теста"""

        pyray.close_window()

    def test01__init__(self):
        """Тестирование метода __init__"""

        self.object = FontManager()
        self.assertTrue(
            self.object._FontManager__fonts == {},
            "Неправильный ответ на тесте 1, в методе __init__ (FontManager)",
        )

    def test02__init__(self):
        """Тестирование метода __init__"""

        font: pyray.Font = pyray.load_font_ex(r"tests\ascii.png", 10, None, 0)
        self.object = FontManager()
        self.object._FontManager__fonts = {
            r"tests\ascii.png": FontSizeCollection({10: font})
        }
        self.assertTrue(
            self.object._FontManager__fonts[r"tests\ascii.png"] is not None,
            "Неправильный ответ на тесте 2, в методе __init__ (FontManager)",
        )

    def test03__del__(self):
        """Тестирование метода __del__"""

        font: pyray.Font = pyray.load_font_ex(r"tests\ascii.png", 10, None, 0)
        self.object = FontManager()
        self.object._FontManager__fonts = {
            r"tests\ascii.png": FontSizeCollection({10: font})
        }
        del self.object
        self.assertFalse(
            hasattr(self, "object"),
            "Неправильный ответ на тесте 3, в методе __del__ (FontManager)",
        )

    def test04__del__(self):
        """Тестирование метода __del__"""

        self.object = FontManager()
        del self.object
        self.assertFalse(
            hasattr(self, "object"),
            "Неправильный ответ на тесте 4, в методе __del__ (FontManager)",
        )

    def test05_load(self):
        """Тестирование метода load"""

        self.object.load(r"tests\ascii.png", 10)
        self.assertTrue(
            self.object._FontManager__fonts[r"tests\ascii.png"] is not None,
            "Неправильный ответ на тесте 5, в методе load (FontManager)",
        )

    def test06_load(self):
        """Тестирование метода load"""

        self.object.load(r"tests\ascii.png", 10)
        self.object.load(r"tests\ascii.png", 10)
        self.assertTrue(
            self.object._FontManager__fonts[r"tests\ascii.png"] is not None,
            "Неправильный ответ на тесте 6, в методе load (FontManager)",
        )

    def test07__getitem__(self):
        """Тестирование метода __getitem__"""

        self.object.load(r"tests\ascii.png", 10)
        self.assertTrue(
            self.object[r"tests\ascii.png"] is not None,
            "Неправильный ответ на тесте 7, в методе __getitem__ (FontManager)",
        )

    def test08__getitem__(self):
        """Тестирование метода __getitem__"""

        self.object.load(r"tests\ascii.png", 10)
        self.object.load(r"tests\ascii.png", 10)
        self.assertTrue(
            self.object[r"tests\ascii.png"] is not None,
            "Неправильный ответ на тесте 8, в методе __getitem__ (FontManager)",
        )

    def test09__setitem__(self):
        """Тестирование метода __setitem__"""

        font: pyray.Font = pyray.load_font_ex(r"tests\ascii.png", 10, None, 0)
        self.object[r"tests\ascii.png"] = font
        self.assertTrue(
            self.object[r"tests\ascii.png"] is not None,
            "Неправильный ответ на тесте 9, в методе __setitem__ (FontManager)",
        )

    def test10__setitem__(self):
        """Тестирование метода __setitem__"""

        font: pyray.Font = pyray.load_font_ex(r"tests\ascii.png", 10, None, 0)
        self.object[r"tests\ascii.png"] = FontSizeCollection({10: font})
        self.object[r"tests\ascii.png"] = FontSizeCollection({10: font})
        self.assertTrue(
            self.object[r"tests\ascii.png"] is not None,
            "Неправильный ответ на тесте 10, в методе __setitem__ (FontManager)",
        )


if __name__ == "__main__":
    unittest.main()
