import unittest
from unittest.mock import MagicMock
from items.items import AbstractItem
from units.inventory import Inventory


class TestInventory(unittest.TestCase):
    def setUp(self):
        self.item_light = MagicMock(spec=AbstractItem)
        self.item_light.mass = 1.0

        self.item_heavy = MagicMock(spec=AbstractItem)
        self.item_heavy.mass = 10.0

        self.item_medium = MagicMock(spec=AbstractItem)
        self.item_medium.mass = 5.0

    def test_initialization(self):
        """Тест инициализации инвентаря"""
        inv = Inventory(maxcapacity=10.0)
        self.assertEqual(inv.maxcapacity, 10.0)
        self.assertEqual(inv.carried, 0)
        self.assertEqual(len(inv.l), 0)

    def test_add_item_success(self):
        """Тест успешного добавления предмета"""
        inv = Inventory(maxcapacity=10.0)
        result = inv.add_item(self.item_light)

        self.assertTrue(result)
        self.assertEqual(len(inv.l), 1)
        self.assertEqual(inv.carried, 1.0)
        self.assertIn(self.item_light, inv.l)

    def test_add_item_failure(self):
        """Тест неудачного добавления предмета (перегруз)"""
        inv = Inventory(maxcapacity=5.0)
        result = inv.add_item(self.item_heavy)

        self.assertFalse(result)
        self.assertEqual(len(inv.l), 0)
        self.assertEqual(inv.carried, 0)

    def test_add_items_all_success(self):
        """Тест успешного добавления нескольких предметов"""
        inv = Inventory(maxcapacity=10.0)
        items_to_add = [self.item_light, self.item_medium]

        result = inv.add_items(items_to_add)

        self.assertTrue(result)
        self.assertEqual(len(inv.l), 2)
        self.assertEqual(inv.carried, 6.0)
        self.assertIn(self.item_light, inv.l)
        self.assertIn(self.item_medium, inv.l)

    def test_add_items_partial_failure(self):
        """Тест частичного добавления предметов (когда один не помещается)"""
        inv = Inventory(maxcapacity=6.0)
        items_to_add = [self.item_light, self.item_medium, self.item_heavy]

        result = inv.add_items(items_to_add)

        self.assertFalse(result)
        self.assertEqual(len(inv.l), 2)
        self.assertEqual(inv.carried, 6.0)
        self.assertIn(self.item_light, inv.l)
        self.assertIn(self.item_medium, inv.l)
        self.assertNotIn(self.item_heavy, inv.l)

    def test_add_items_empty_list(self):
        """Тест добавления пустого списка предметов"""
        inv = Inventory(maxcapacity=10.0)
        result = inv.add_items([])

        self.assertTrue(result)
        self.assertEqual(len(inv.l), 0)
        self.assertEqual(inv.carried, 0)

    def test_multiple_adds(self):
        """Тест последовательного добавления предметов"""
        inv = Inventory(maxcapacity=15.0)

        result1 = inv.add_item(self.item_medium)
        self.assertTrue(result1)
        self.assertEqual(inv.carried, 5.0)

        result2 = inv.add_item(self.item_heavy)
        self.assertTrue(result2)
        self.assertEqual(inv.carried, 15.0)

        result3 = inv.add_item(self.item_light)
        self.assertFalse(result3)
        self.assertEqual(inv.carried, 15.0)

        self.assertEqual(len(inv.l), 2)


if __name__ == "__main__":
    unittest.main()
