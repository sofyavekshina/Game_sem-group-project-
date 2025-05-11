import unittest

from gen.noise import *


class Test1AbstractGenerationRule(unittest.TestCase):
    def setUp(self):
        self.noise: AbstractGenerationRule = Noise2D()

    def test1__and__(self):
        noise: AbstractGenerationRule = Noise2D()
        val = (self.noise[0, 15] + noise[0, 15]) / 2
        self.assertTrue(
            val == (self.noise & noise)[0, 15],
            "Неправильный ответ на тесте 1, в методе __and__ (AbstractGenerationRule)",
        )

    def test2__and__(self):
        noise1: AbstractGenerationRule = Noise2D()
        noise2: AbstractGenerationRule = Noise2D()
        noise3: AbstractGenerationRule = CombinedGenerationRule([noise1, noise2])
        val = (self.noise[0, 15] + noise3[0, 15]) / 2
        self.assertTrue(
            val == (noise3 & self.noise)[0, 15],
            "Неправильный ответ на тесте 2, в методе __and__ (AbstractGenerationRule)",
        )


class Test2CombinedGenerationRule(unittest.TestCase):
    def setUp(self):
        self.noise: AbstractGenerationRule = Noise2D()

    def test1__getitem__(self):
        noise: AbstractGenerationRule = Noise2D()
        combined: CombinedGenerationRule = CombinedGenerationRule([self.noise, noise])
        val = (noise[0, 15] + self.noise[0, 15]) / 2
        self.assertTrue(
            val == combined[0, 15],
            "Неправильный ответ на тесте 1, в методе __getitem__ (CombinedGenerationRule)",
        )

    def test2__getitem__(self):
        noise1: AbstractGenerationRule = Noise2D()
        noise2: AbstractGenerationRule = Noise2D()
        combined: AbstractGenerationRule = CombinedGenerationRule(
            [noise1, noise2, self.noise]
        )
        val = (noise1[0, 15] + noise2[0, 15] + self.noise[0, 15]) / 3
        self.assertTrue(
            val == combined[0, 15],
            "Неправильный ответ на тесте 2, в методе __getitem__ (CombinedGenerationRule)",
        )


class Test3Noise2D(unittest.TestCase):
    def setUp(self):
        self.noise: AbstractGenerationRule = Noise2D()

    def test1__getitem__(self):
        self.assertTrue(
            self.noise[0, 15] == self.noise._Noise2D__noise.noise(0, 15),
            "Неправильный ответ на тесте 1, в методе __getitem__ (Noise2D)",
        )

    def test2__getitem__(self):
        self.assertTrue(
            self.noise[15, 15] == self.noise._Noise2D__noise.noise(15, 15),
            "Неправильный ответ на тесте 2, в методе __getitem__ (Noise2D)",
        )


class Test4RandomNoise(unittest.TestCase):
    def setUp(self):
        self.noise: AbstractGenerationRule

    def test1__getitem__(self):
        gen = Random(30102009)
        self.noise: AbstractGenerationRule = RandomNoise(30102009)
        self.assertTrue(
            self.noise[0, 15] == gen.random(),
            "Неправильный ответ на тесте 1, в методе __getitem__ (RandomNoise)",
        )

    def test2__getitem__(self):
        gen = Random(20242025)
        self.noise: AbstractGenerationRule = RandomNoise(20242025)
        self.assertTrue(
            self.noise[15, 15] == gen.random(),
            "Неправильный ответ на тесте 2, в методе __getitem__ (RandomNoise)",
        )


if __name__ == "__main__":
    unittest.main()
