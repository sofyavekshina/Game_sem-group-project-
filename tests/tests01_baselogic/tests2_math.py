import unittest
import math
from baselogic.math import (
    Vector2,
    Vector2Int,
    vector_min,
    vector_max,
    vector2_to_vector2int,
)


class TestVector2(unittest.TestCase):
    def test_initialization(self):
        """Тест инициализации Vector2"""
        # Инициализация числами
        v1 = Vector2(1.5, 2.5)
        self.assertEqual(v1.x, 1.5)
        self.assertEqual(v1.y, 2.5)

        # Инициализация другим Vector2
        v2 = Vector2(v1)
        self.assertEqual(v2.x, 1.5)
        self.assertEqual(v2.y, 2.5)

        # Инициализация целыми числами
        v3 = Vector2(1, 2)
        self.assertEqual(v3.x, 1.0)
        self.assertEqual(v3.y, 2.0)

    def test_addition(self):
        """Тест сложения Vector2"""
        v1 = Vector2(1.5, 2.5)
        v2 = Vector2(0.5, 1.5)

        # Сложение с другим вектором
        result = v1 + v2
        self.assertEqual(result.x, 2.0)
        self.assertEqual(result.y, 4.0)

        # Сложение с числом
        result = v1 + 1
        self.assertEqual(result.x, 2.5)
        self.assertEqual(result.y, 3.5)

    def test_subtraction(self):
        """Тест вычитания Vector2"""
        v1 = Vector2(3.0, 4.0)
        v2 = Vector2(1.5, 2.5)

        # Вычитание вектора
        result = v1 - v2
        self.assertEqual(result.x, 1.5)
        self.assertEqual(result.y, 1.5)

        # Вычитание числа
        result = v1 - 1
        self.assertEqual(result.x, 2.0)
        self.assertEqual(result.y, 3.0)

    def test_multiplication(self):
        """Тест умножения Vector2"""
        v1 = Vector2(2.0, 3.0)
        v2 = Vector2(1.5, 2.0)

        # Умножение на вектор
        result = v1 * v2
        self.assertEqual(result.x, 3.0)
        self.assertEqual(result.y, 6.0)

        # Умножение на число
        result = v1 * 2
        self.assertEqual(result.x, 4.0)
        self.assertEqual(result.y, 6.0)

    def test_division(self):
        """Тест деления Vector2"""
        v1 = Vector2(4.0, 6.0)
        v2 = Vector2(2.0, 3.0)

        # Деление на вектор
        result = v1 / v2
        self.assertEqual(result.x, 2.0)
        self.assertEqual(result.y, 2.0)

        # Деление на число
        result = v1 / 2
        self.assertEqual(result.x, 2.0)
        self.assertEqual(result.y, 3.0)

        # Целочисленное деление
        result = v1 // 2
        self.assertEqual(result.x, 2.0)
        self.assertEqual(result.y, 3.0)

    def test_rotate(self):
        """Тест поворота Vector2"""
        v = Vector2(1, 0)

        # Поворот на 90 градусов
        v.rotate(90)
        self.assertAlmostEqual(v.x, 0.0, places=6)
        self.assertAlmostEqual(v.y, 1.0, places=6)

        # Поворот на 180 градусов
        v.rotate(90)
        self.assertAlmostEqual(v.x, -1.0, places=6)
        self.assertAlmostEqual(v.y, 0.0, places=6)

    def test_str(self):
        """Тест строкового представления Vector2"""
        v = Vector2(1.5, 2.5)
        self.assertEqual(str(v), "1.5 2.5")


class TestVector2Int(unittest.TestCase):
    def test_initialization(self):
        """Тест инициализации Vector2Int"""
        # Инициализация целыми числами
        v1 = Vector2Int(1, 2)
        self.assertEqual(v1.x, 1)
        self.assertEqual(v1.y, 2)

        # Инициализация вещественными числами
        v2 = Vector2Int(1.5, 2.5)
        self.assertEqual(v2.x, 1)
        self.assertEqual(v2.y, 2)

        # Инициализация Vector2
        v3 = Vector2Int(Vector2(1.5, 2.5))
        self.assertEqual(v3.x, 1)
        self.assertEqual(v3.y, 2)

    def test_addition(self):
        """Тест сложения Vector2Int"""
        v1 = Vector2Int(1, 2)
        v2 = Vector2Int(3, 4)

        # Сложение с другим вектором
        result = v1 + v2
        self.assertEqual(result.x, 4)
        self.assertEqual(result.y, 6)

        # Сложение с числом
        result = v1 + 2
        self.assertEqual(result.x, 3)
        self.assertEqual(result.y, 4)

    def test_subtraction(self):
        """Тест вычитания Vector2Int"""
        v1 = Vector2Int(5, 7)
        v2 = Vector2Int(2, 3)

        # Вычитание вектора
        result = v1 - v2
        self.assertEqual(result.x, 3)
        self.assertEqual(result.y, 4)

        # Вычитание числа
        result = v1 - 1
        self.assertEqual(result.x, 4)
        self.assertEqual(result.y, 6)

    def test_multiplication(self):
        """Тест умножения Vector2Int"""
        v1 = Vector2Int(2, 3)
        v2 = Vector2Int(3, 4)

        # Умножение на вектор
        result = v1 * v2
        self.assertEqual(result.x, 6)
        self.assertEqual(result.y, 12)

        # Умножение на число
        result = v1 * 2
        self.assertEqual(result.x, 4)
        self.assertEqual(result.y, 6)

    def test_division(self):
        """Тест деления Vector2Int"""
        v1 = Vector2Int(5, 7)
        v2 = Vector2Int(2, 3)

        # Целочисленное деление на вектор
        result = v1 // v2
        self.assertEqual(result.x, 2)
        self.assertEqual(result.y, 2)

        # Целочисленное деление на число
        result = v1 // 2
        self.assertEqual(result.x, 2)
        self.assertEqual(result.y, 3)

    def test_str(self):
        """Тест строкового представления Vector2Int"""
        v = Vector2Int(1, 2)
        self.assertEqual(str(v), "1 2")


class TestHelperFunctions(unittest.TestCase):
    def test_vector_min(self):
        """Тест функции vector_min"""
        # Для Vector2
        v1 = Vector2(1.5, 3.0)
        v2 = Vector2(2.0, 2.5)
        result = vector_min(v1, v2)
        self.assertEqual(result.x, 1.5)
        self.assertEqual(result.y, 2.5)
        self.assertIsInstance(result, Vector2)

        # Для Vector2Int
        v1 = Vector2Int(1, 3)
        v2 = Vector2Int(2, 2)
        result = vector_min(v1, v2)
        self.assertEqual(result.x, 1)
        self.assertEqual(result.y, 2)
        self.assertIsInstance(result, Vector2Int)

    def test_vector_max(self):
        """Тест функции vector_max"""
        # Для Vector2
        v1 = Vector2(1.5, 3.0)
        v2 = Vector2(2.0, 2.5)
        result = vector_max(v1, v2)
        self.assertEqual(result.x, 2.0)
        self.assertEqual(result.y, 3.0)
        self.assertIsInstance(result, Vector2)

        # Для Vector2Int
        v1 = Vector2Int(1, 3)
        v2 = Vector2Int(2, 2)
        result = vector_max(v1, v2)
        self.assertEqual(result.x, 2)
        self.assertEqual(result.y, 3)
        self.assertIsInstance(result, Vector2Int)

    def test_vector2_to_vector2int(self):
        """Тест функции vector2_to_vector2int"""
        v = Vector2(1.5, 2.9)
        result = vector2_to_vector2int(v)
        self.assertEqual(result.x, 1)
        self.assertEqual(result.y, 2)
        self.assertIsInstance(result, Vector2Int)


if __name__ == "__main__":
    unittest.main()
