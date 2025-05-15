"""Модуль с различными вспомогательными классами"""

from typing import Self
import math


class Vector2:
    """Класс точки/вектора/размера на плоскости с вещественными значениями"""

    def __init__(self, x: float | int = 0, y: float | int = 0):
        self.x: float = float(x)
        self.y: float = float(y)

    def __add__(self, obj: Self) -> Self:
        return Vector2(self.x + obj.x, self.y + obj.y)

    def __sub__(self, obj: Self) -> Self:
        return Vector2(self.x - obj.x, self.y - obj.y)

    def __truediv__(self, val: float | int | Self) -> Self:
        if isinstance(val, Vector2):
            return Vector2(self.x / val.x, self.y / val.y)
        return Vector2(self.x / val, self.y / val)

    def __floordiv__(self, val: float | int | Self) -> Self:
        if isinstance(val, Vector2):
            return Vector2(self.x // val.x, self.y // val.y)
        return Vector2(self.x // val, self.y // val)

    def __mul__(self, val: float | int | Self) -> Self:
        if isinstance(val, Vector2):
            return Vector2(self.x * val.x, self.y * val.y)
        return Vector2(self.x * val, self.y * val)

    def __str__(self):
        return f"{self.x} {self.y}"

    def rotate(self, degrees: int | float):
        angle_radians = math.radians(degrees)
        x_new = self.x * math.cos(angle_radians) - self.y * math.sin(angle_radians)
        y_new = self.x * math.sin(angle_radians) + self.y * math.cos(angle_radians)

        self.x, self.y = x_new, y_new


class Vector2Int:
    """Класс точки/вектора/размера на плоскости с целочисленными значениями"""

    def __init__(self, x: int | float = 0, y: int | float = 0):
        self.x: int = int(x)
        self.y: int = int(y)

    def __add__(self, obj: Self) -> Self:
        return Vector2Int(self.x + obj.x, self.y + obj.y)

    def __sub__(self, obj: Self) -> Self:
        return Vector2Int(self.x - obj.x, self.y - obj.y)

    def __floordiv__(self, val: int | Self) -> Self:
        if isinstance(val, Vector2Int):
            return Vector2Int(self.x // val.x, self.y // val.y)
        return Vector2Int(self.x // val, self.y // val)

    def __mul__(self, val: int | Self) -> Self:
        if isinstance(val, Vector2Int):
            return Vector2Int(self.x * val.x, self.y * val.y)
        return Vector2Int(self.x * val, self.y * val)

    def __str__(self):
        return f"{self.x} {self.y}"


def vector_min(
    vec1: Vector2 | Vector2Int, vec2: Vector2 | Vector2Int
) -> Vector2 | Vector2Int:
    return type(vec1)(min(vec1.x, vec2.x), min(vec1.y, vec2.y))


def vector_max(
    vec1: Vector2 | Vector2Int, vec2: Vector2 | Vector2Int
) -> Vector2 | Vector2Int:
    return type(vec1)(max(vec1.x, vec2.x), max(vec1.y, vec2.y))
    
def vector2_to_vector2int (vector : Vector2):
    return Vector2Int(vector.x, vector.y)
