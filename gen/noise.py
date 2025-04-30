from perlin_noise import PerlinNoise
from functools import cache
from random import random, Random


class AbstractGenerationRule:
    """
    Правила генерации
    ===
    Правило генерации возвращает значение от 0 до 1 на каждую координату.

    ```
    n = Noise2D()
    if n[15,25]>0.9: print("хммм")
    ```

    Комбинирование
    ------------------------------------

    ```
    r1 = Noise2D()
    r2 = RandomNoise()

    combined: CombinedGenerationRule = r1 & r2
    print(combined[69,42]) # среднее арифметическое
    ```
    """

    def __init__(self, *args): ...
    def __getitem__(self, pos: tuple[float, float]) -> float: ...
    def __and__(self, other: "AbstractGenerationRule") -> "CombinedGenerationRule":
        if isinstance(self, CombinedGenerationRule):
            return CombinedGenerationRule(self.__l + other)
        return CombinedGenerationRule([self, other])


class CombinedGenerationRule(AbstractGenerationRule):
    """Среднее арифметическое использованных правил
    Результат AbstractGenerationRule & AbstractGenerationRule"""

    def __init__(self, l: list[AbstractGenerationRule]):
        self.__l = l

    def __getitem__(self, pos):  # среднее
        s = 0
        for i in self.__l:
            s += i[pos]
        return s / len(self.__l)


class Noise2D(AbstractGenerationRule):
    """Шум перлина"""

    def __init__(self, octaves: float = 1, seed: int | None = None):
        self.__noise = PerlinNoise(octaves, seed)

    def __getitem__(self, pos):
        return self.__noise.noise(pos)


class RandomNoise(AbstractGenerationRule):
    """Случайный обрывистый шум. Пригодится для создания камней и деревьев"""

    def __init__(self, seed: int | None = None):
        self.__gen = Random(seed)

    @cache  # сохраняет результат для каждой координаты
    def __getitem__(self, pos):
        return self.__gen.random()
