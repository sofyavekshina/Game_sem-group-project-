"""Модуль с различными вспомогательными классами"""

from typing import Self

deltatime: int = 0


class Vector2:
    """Класс точки/вектора/размера на плоскости с вещественными значениями"""

    def __init__(self, x: float | int = 0, y: float | int = 0):
        self.x: float = float(x)
        self.y: float = float(y)

    def __add__(self, obj: Self) -> Self:
        return Vector2(self.x + obj.x, self.y + obj.y)

    def __sub__(self, obj: Self) -> Self:
        return Vector2(self.x - obj.x, self.y - obj.y)

    def __truediv__(self, val: float | int) -> Self:
        return Vector2(self.x / val, self.y / val)

    def __mul__(self, val: float | int) -> Self:
        return Vector2(self.x * val, self.y * val)

    def __str__(self):
        return f"{self.x} {self.y}"


class Vector2Int:
    """Класс точки/вектора/размера на плоскости с целочисленными значениями"""

    def __init__(self, x: int | float = 0, y: int | float = 0):
        self.x: int = int(x)
        self.y: int = int(y)

    def __add__(self, obj: Self) -> Self:
        return Vector2Int(self.x + obj.x, self.y + obj.y)

    def __sub__(self, obj: Self) -> Self:
        return Vector2Int(self.x - obj.x, self.y - obj.y)

    def __floordiv__(self, val: int) -> Self:
        return Vector2Int(self.x // val, self.y // val)

    def __mul__(self, val: int) -> Self:
        return Vector2Int(self.x * val, self.y * val)

    def __str__(self):
        return f"{self.x} {self.y}"
    
def vector2_to_vector2int (vector : Vector2):
    return Vector2Int(vector.x, vector.y)
