"""Модуль с различными вспомогательными классами"""

from typing import Self

class Vector2:
    def __init__(self, x: float = 0, y: float = 0):
        self.x: float = x
        self.y: float = y
    
    def __add__(self, obj: Self) -> Self:
        return Vector2(self.x + obj.x, self.y + obj.y)
    
    def __sub__(self, obj: Self) -> Self:
        return Vector2(self.x - obj.x, self.y - obj.y)
    
    def __str__(self):
        return f"{self.x} {self.y}"


class Vector2Int:
    def __init__(self, x: int = 0, y: int = 0):
        self.x: int = x
        self.y: int = y
    
    def __add__(self, obj: Self) -> Self:
        return Vector2Int(self.x + obj.x, self.y + obj.y)
    
    def __sub__(self, obj: Self) -> Self:
        return Vector2Int(self.x - obj.x, self.y - obj.y)
    
    def __str__(self):
        return f"{self.x} {self.y}"