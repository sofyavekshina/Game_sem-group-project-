"""Тестирование файла math.py"""

import unittest

from baselogic.math import Vector2, Vector2Int
from math import sqrt


class Test1Vector2(unittest.TestCase):
    """Тестирование класса Vector2"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""

        self.vector: Vector2 = Vector2(10, 10)
        self.eps: float = 1e-6

    def test01__add__(self):
        """Тестирование метода __add__"""

        vector: Vector2 = Vector2(10, 10)
        result = self.vector + vector
        self.assertTrue(
            result.x == 20 and result.y == 20,
            "Неправильный ответ на тесте 1, в методе __add__ (Vector2)",
        )

    def test02__add__(self):
        """Тестирование метода __add__"""

        vector: Vector2 = Vector2(-10, -10)
        result = self.vector + vector
        self.assertTrue(
            result.x == 0 and result.y == 0,
            "Неправильный ответ на тесте 2, в методе __add__ (Vector2)",
        )

    def test03_add__(self):
        """Тестирование метода __add__"""

        vector: Vector2 = Vector2(10.5, 10.5)
        result = self.vector + vector
        self.assertTrue(
            result.x == 20.5 and result.y == 20.5,
            "Неправильный ответ на тесте 3, в методе __add__ (Vector2)",
        )

    def test04__sub__(self):
        """Тестирование метода __sub__"""

        vector: Vector2 = Vector2(10, 10)
        result = self.vector - vector
        self.assertTrue(
            result.x == 0 and result.y == 0,
            "Неправильный ответ на тесте 4, в методе __sub__ (Vector2)",
        )

    def test05__sub__(self):
        """Тестирование метода __sub__"""

        vector: Vector2 = Vector2(-10, -10)
        result = self.vector - vector
        self.assertTrue(
            result.x == 20 and result.y == 20,
            "Неправильный ответ на тесте 5, в методе __sub__ (Vector2)",
        )

    def test06__sub__(self):
        """Тестирование метода __sub__"""

        vector: Vector2 = Vector2(10.5, 10.5)
        result = self.vector - vector
        self.assertTrue(
            result.x == -0.5 and result.y == -0.5,
            "Неправильный ответ на тесте 6, в методе __sub__ (Vector2)",
        )

    def test07__truediv__(self):
        """Тестирование метода __truediv__"""

        val: int = 1
        result = self.vector / val
        self.assertTrue(
            result.x == 10 and result.y == 10,
            "Неправильный ответ на тесте 7, в методе __truediv__ (Vector2)",
        )

    def test08__truediv__(self):
        """Тестирование метода __truediv__"""

        val: int = -1
        result = self.vector / val
        self.assertTrue(
            result.x == -10 and result.y == -10,
            "Неправильный ответ на тесте 8, в методе __truediv__ (Vector2)",
        )

    def test09__truediv__(self):
        """Тестирование метода __truediv__"""

        val: float = 0.5
        result = self.vector / val
        self.assertTrue(
            result.x == 20 and result.y == 20,
            "Неправильный ответ на тесте 9, в методе __truediv__ (Vector2)",
        )

    def test10__mul__(self):
        """Тестирование метода __mul__"""

        val: int = 1
        result = self.vector * val
        self.assertTrue(
            result.x == 10 and result.y == 10,
            "Неправильный ответ на тесте 19, в методе __mul__ (Vector2)",
        )

    def test11__mul__(self):
        """Тестирование метода __mul__"""

        val: int = -1
        result = self.vector * val
        self.assertTrue(
            result.x == -10 and result.y == -10,
            "Неправильный ответ на тесте 11, в методе __mul__ (Vector2)",
        )

    def test12__mul__(self):
        """Тестирование метода __mul__"""

        val: float = 2
        result = self.vector * val
        self.assertTrue(
            result.x == 20 and result.y == 20,
            "Неправильный ответ на тесте 12, в методе __mul__ (Vector2)",
        )

    def test13__str__(self):
        """Тестирование метода __str__"""

        self.vector: Vector2 = Vector2(10, 10)
        self.assertTrue(
            str(self.vector) == "10.0 10.0",
            "Неправильный ответ на тесте 13, в методе __str__ (Vector2)",
        )

    def test14__str__(self):
        """Тестирование метода __str__"""

        self.vector: Vector2 = Vector2(-10, -10)
        self.assertTrue(
            str(self.vector) == "-10.0 -10.0",
            "Неправильный ответ на тесте 14, в методе __str__ (Vector2)",
        )

    def test15__str__(self):
        """Тестирование метода __str__"""

        self.vector: Vector2 = Vector2(10.5, 10.5)
        self.assertTrue(
            str(self.vector) == "10.5 10.5",
            "Неправильный ответ на тесте 15, в методе __str__ (Vector2)",
        )

    def test16__rotate__(self):
        """Тестирование метода __rotate__"""

        self.vector.rotate(0)
        self.assertTrue(
            abs(self.vector.x - 10) <= self.eps and (self.vector.y - 10) <= self.eps,
            "Неправильный ответ на тесте 16, в методе __rotate__ (Vector2)",
        )

    def test17__rotate__(self):
        """Тестирование метода __rotate__"""

        self.vector.rotate(90)
        self.assertTrue(
            abs(self.vector.x + 10) <= self.eps and (self.vector.y - 10) <= self.eps,
            "Неправильный ответ на тесте 17, в методе __rotate__ (Vector2)",
        )

    def test18__rotate__(self):
        """Тестирование метода __rotate__"""

        self.vector.rotate(-45)
        self.assertTrue(
            abs(self.vector.x - 10 * sqrt(2)) <= self.eps and self.vector.y <= self.eps,
            "Неправильный ответ на тесте 18, в методе __rotate__ (Vector2)",
        )


class Test2Vector2Int(unittest.TestCase):
    """Тестирование класса Vector2Int"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""

        self.vector: Vector2Int = Vector2Int(10, 10)

    def test01__add__(self):
        """Тестирование метода __add__"""

        vector: Vector2Int = Vector2Int(10, 10)
        result = self.vector + vector
        self.assertTrue(
            result.x == 20 and result.y == 20,
            "Неправильный ответ на тесте 1, в методе __add__ (Vector2Int)",
        )

    def test02__add__(self):
        """Тестирование метода __add__"""

        vector: Vector2Int = Vector2Int(-10, -10)
        result = self.vector + vector
        self.assertTrue(
            result.x == 0 and result.y == 0,
            "Неправильный ответ на тесте 2, в методе __add__ (Vector2Int)",
        )

    def test03__sub__(self):
        """Тестирование метода __sub__"""

        vector: Vector2Int = Vector2Int(10, 10)
        result = self.vector - vector
        self.assertTrue(
            result.x == 0 and result.y == 0,
            "Неправильный ответ на тесте 3, в методе __sub__ (Vector2Int)",
        )

    def test04__sub__(self):
        """Тестирование метода __sub__"""

        vector: Vector2Int = Vector2Int(-10, -10)
        result = self.vector - vector
        self.assertTrue(
            result.x == 20 and result.y == 20,
            "Неправильный ответ на тесте 4, в методе __sub__ (Vector2Int)",
        )

    def test05__floordiv__(self):
        """Тестирование метода __floordiv__"""

        val: int = 1
        result = self.vector // val
        self.assertTrue(
            result.x == 10 and result.y == 10,
            "Неправильный ответ на тесте 5, в методе __floordiv__ (Vector2Int)",
        )

    def test06__floordiv__(self):
        """Тестирование метода __floordiv__"""

        val: int = -1
        result = self.vector // val
        self.assertTrue(
            result.x == -10 and result.y == -10,
            "Неправильный ответ на тесте 6, в методе __floordiv__ (Vector2Int)",
        )

    def test07__floordiv__(self):
        """Тестирование метода __floordiv__"""

        val: float = 3
        result = self.vector // val
        self.assertTrue(
            result.x == 3 and result.y == 3,
            "Неправильный ответ на тесте 7, в методе __floordiv__ (Vector2Int)",
        )

    def test08__mul__(self):
        """Тестирование метода __mul__"""

        val: int = 1
        result = self.vector * val
        self.assertTrue(
            result.x == 10 and result.y == 10,
            "Неправильный ответ на тесте 8, в методе __mul__ (Vector2Int)",
        )

    def test09__mul__(self):
        """Тестирование метода __mul__"""

        val: int = -1
        result = self.vector * val
        self.assertTrue(
            result.x == -10 and result.y == -10,
            "Неправильный ответ на тесте 9, в методе __mul__ (Vector2Int)",
        )

    def test10__mul__(self):
        """Тестирование метода __mul__"""

        val: float = 2
        result = self.vector * val
        self.assertTrue(
            result.x == 20 and result.y == 20,
            "Неправильный ответ на тесте 10, в методе __mul__ (Vector2Int)",
        )

    def test11__str__(self):
        """Тестирование метода __str__"""

        self.vector: Vector2Int = Vector2Int(10, 10)
        self.assertTrue(
            str(self.vector) == "10 10",
            "Неправильный ответ на тесте 11, в методе __str__ (Vector2Int)",
        )

    def test12__str__(self):
        """Тестирование метода __str__"""

        self.vector: Vector2Int = Vector2Int(-10, -10)
        self.assertTrue(
            str(self.vector) == "-10 -10",
            "Неправильный ответ на тесте 12, в методе __str__ (Vector2Int)",
        )

    def test13__str__(self):
        """Тестирование метода __str__"""

        self.vector: Vector2Int = Vector2Int(10.5, 10.5)
        self.assertTrue(
            str(self.vector) == "10 10",
            "Неправильный ответ на тесте 13, в методе __str__ (Vector2Int)",
        )


if __name__ == "__main__":
    unittest.main()
