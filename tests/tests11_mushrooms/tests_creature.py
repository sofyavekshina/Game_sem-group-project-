import unittest
from unittest.mock import patch, MagicMock
from mushrooms.creature import Creature, Mushroom, Slider, Longlegger, Walker, Smallcolony, Middlecolony, Largecolony
from baselogic.math import Vector2
import random

class TestCreature(unittest.TestCase):
    def setUp(self):
        # Создаем mock для абстрактного класса Creature
        self.creature = Creature(
            path="test.png",
            name="test_creature",
            pos=Vector2(1, 1),
            scale=1.0,
            z_index=1,
            is_active=True,
            tags={"creature"},
            max_hp=100,
            speed=5,
            restoring_speed=2
        )
        # Патчим абстрактные методы
        self.creature.check = MagicMock()
        self.creature.update = MagicMock()

    def test_initialization(self):
        """Тест инициализации Creature"""
        self.assertEqual(self.creature.max_hp, 100)
        self.assertEqual(self.creature.hp, 100)
        self.assertEqual(self.creature.speed, 5)
        self.assertEqual(self.creature.restoring_speed, 2)

    def test_change_hp(self):
        """Тест изменения HP"""
        # Увеличение HP
        self.creature.change_hp(10)
        self.assertEqual(self.creature.hp, 100)  # Не должно превышать max_hp
        
        # Уменьшение HP
        self.creature.change_hp(-50)
        self.assertEqual(self.creature.hp, 50)
        
        # Попытка уйти в минус
        self.creature.change_hp(-100)
        self.assertEqual(self.creature.hp, 0)

    def test_get_hp(self):
        """Тест получения текущего HP"""
        self.assertEqual(self.creature.get_hp(), 100)
        self.creature.hp = 50
        self.assertEqual(self.creature.get_hp(), 50)

class TestMushroom(unittest.TestCase):
    @patch('mushrooms.creature.rand')
    @patch('mushrooms.creature.probability_per_frame')
    def setUp(self, mock_probability, mock_random):
        self.mock_probability = mock_probability
        self.mock_random = mock_random
        self.mock_random.return_value = 0.5  # Значение по умолчанию
        
        self.mushroom = Mushroom(
            path="mushroom.png",
            name="test_mushroom",
            pos=Vector2(1, 1),
            scale=1.0,
            z_index=4,
            is_active=True,
            tags={"mushroom", "unit"},
            max_hp=20,
            speed=3,
            restoring_speed=3
        )
        # Заглушка для абстрактных методов
        self.mushroom.check = MagicMock()

    def test_initialization(self):
        """Тест инициализации Mushroom"""
        self.assertEqual(self.mushroom.max_hp, 20)
        self.assertEqual(self.mushroom.speed, 3)
        self.assertEqual(self.mushroom.restoring_speed, 3)
        self.assertFalse(self.mushroom.is_aggresive)
        self.assertEqual(self.mushroom.aggresive_probability, 5)
        self.assertEqual(len(self.mushroom.actions), 1)


class TestMushroomSubclasses(unittest.TestCase):
    def test_slider_initialization(self):
        """Тест инициализации Slider"""
        slider = Slider(
            pos=Vector2(1, 1),
            is_active=True
        )
        self.assertEqual(slider.max_hp, 1)
        self.assertEqual(slider.speed, 3)
        self.assertEqual(slider.coefficient_a, 0.5)
        self.assertEqual(slider.name, "slider")

    def test_longlegger_initialization(self):
        """Тест инициализации Longlegger"""
        longlegger = Longlegger(
            pos=Vector2(1, 1),
            is_active=True
        )
        self.assertEqual(longlegger.max_hp, 20)
        self.assertEqual(longlegger.speed, 7)
        self.assertEqual(longlegger.coefficient_a, 0.6)
        self.assertEqual(longlegger.name, "longlegger")

    def test_walker_initialization(self):
        """Тест инициализации Walker"""
        walker = Walker(
            pos=Vector2(1, 1),
            is_active=True
        )
        self.assertEqual(walker.max_hp, 15)
        self.assertEqual(walker.speed, 4)
        self.assertEqual(walker.coefficient_a, 0.4)
        self.assertEqual(walker.name, "walker")

    def test_smallcolony_initialization(self):
        """Тест инициализации Smallcolony"""
        smallcolony = Smallcolony(
            pos=Vector2(1, 1),
            is_active=True
        )
        self.assertEqual(smallcolony.max_hp, 5)
        self.assertEqual(smallcolony.speed, 3)
        self.assertEqual(smallcolony.coefficient_a, 0)
        self.assertEqual(smallcolony.name, "smallcolony")

    def test_middlecolony_initialization(self):
        """Тест инициализации Middlecolony"""
        middlecolony = Middlecolony(
            pos=Vector2(1, 1),
            is_active=True
        )
        self.assertEqual(middlecolony.max_hp, 10)
        self.assertEqual(middlecolony.speed, 3)
        self.assertEqual(middlecolony.coefficient_a, 0.1)
        self.assertEqual(middlecolony.name, "middlecolony")

    def test_largecolony_initialization(self):
        """Тест инициализации Largecolony"""
        largecolony = Largecolony(
            pos=Vector2(1, 1),
            is_active=True
        )
        self.assertEqual(largecolony.max_hp, 30)
        self.assertEqual(largecolony.speed, 3)
        self.assertEqual(largecolony.coefficient_a, 0.2)
        self.assertEqual(largecolony.name, "largecolony")

if __name__ == '__main__':
    unittest.main()