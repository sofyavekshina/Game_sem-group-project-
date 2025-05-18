import unittest
from unittest.mock import patch, MagicMock
from mushrooms.population_manager import (
    AbstractPopulationManager,
    MushroomPopulationManager,
)
from mushrooms.creature import Creature, Walker, Longlegger

class TestAbstractPopulationManager(unittest.TestCase):
    @patch("baselogic.scene.Scene")
    def setUp(self, mock_scene):
        class TestPopulationManager(AbstractPopulationManager):
            def __init__(self, max_count, scene):
                super().__init__(max_count, scene)

            def add(self, creature):
                super().add(creature)

            def update(self):
                pass

            def check(self):
                pass

        self.mock_scene = mock_scene
        self.manager = TestPopulationManager(10, self.mock_scene)

    def test_initialization(self):
        """Тест инициализации абстрактного менеджера"""
        self.assertEqual(self.manager.max_count_of_creatures, 10)
        self.assertEqual(self.manager.scene, self.mock_scene)
        self.assertEqual(self.manager.species, [])

    def test_delete_creature(self):
        """Тест удаления существа"""
        creature_id = 123
        self.manager.delete(creature_id)
        self.mock_scene.objects.remove_by_id.assert_called_once_with(creature_id)


class TestMushroomPopulationManager(unittest.TestCase):
    @patch("mushrooms.population_manager.request")
    @patch("mushrooms.population_manager.rand")
    @patch("mushrooms.population_manager.probability_per_frame")
    @patch("baselogic.scene.Scene")
    def setUp(self, mock_probability, mock_random, mock_request, mock_scene):
        self.mock_probability = mock_probability
        self.mock_random = mock_random
        self.mock_request = mock_request

        self.mock_request.return_value = 0.5
        self.mock_random.return_value = 0.3
        self.mock_probability.return_value = 0.1

        self.mock_scene = mock_scene
        self.mock_scene.scene.objects.get_all_by_tag.return_value = MagicMock()
        self.mock_scene.objects.get_all_by_tag.return_value.get_all_by_name.return_value = (
            []
        )

        self.manager = MushroomPopulationManager(self.mock_scene)

    def test_initialization(self):
        """Тест инициализации грибного менеджера"""
        self.assertEqual(self.manager.max_count_of_creatures, 100)
        self.assertEqual(self.manager.species, [Walker, Longlegger])
        self.mock_request.assert_not_called()

    @patch("mushrooms.population_manager.Walker")
    @patch("mushrooms.population_manager.Longlegger")
    def test_add_creature(self, mock_longlegger, mock_walker):
        """Тест добавления нового существа"""
        test_cases = [
            (0.3, mock_walker),
            (0.7, mock_longlegger),
        ]

        for rand_value, expected_creature in test_cases:
            with self.subTest(rand_value=rand_value):
                self.mock_random.return_value = rand_value
                mock_creature = MagicMock()
                expected_creature.return_value = mock_creature

                self.manager.add()

                self.mock_scene.objects.add.assert_called()

    @patch("mushrooms.population_manager.request")
    def test_check_method(self, mock_request):
        """Тест метода check"""
        mock_request.side_effect = [
            0.2,
            0.3,
            0.4,
        ]

        mock_walker1 = MagicMock(spec=Walker)
        mock_walker1.name = "walker"
        mock_walker2 = MagicMock(spec=Walker)
        mock_walker2.name = "walker"
        mock_longlegger = MagicMock(spec=Longlegger)
        mock_longlegger.name = "longlegger"

        mock_mushrooms = MagicMock()
        mock_mushrooms.get_all_by_name.side_effect = [
            [mock_walker1, mock_walker2],
            [mock_longlegger],
        ]
        self.mock_scene.objects.get_all_by_tag.return_value = mock_mushrooms

        self.manager.check()

        self.assertEqual(mock_request.call_count, 3)

        mock_walker1.check.assert_called_once_with(0.3)
        mock_walker2.check.assert_called_once_with(0.3)
        mock_longlegger.check.assert_called_once_with(0.4)

    @patch.object(MushroomPopulationManager, "add")
    @patch.object(MushroomPopulationManager, "check")
    def test_update_method(self, mock_check, mock_add):
        """Тест метода update"""
        self.mock_probability.return_value = 0.1
        self.mock_random.return_value = 0.05

        mock_creature_alive = MagicMock(spec=Creature)
        mock_creature_alive.get_hp.return_value = 10
        mock_creature_dead = MagicMock(spec=Creature)
        mock_creature_dead.get_hp.return_value = 0

        self.mock_scene.objects.get_all_by_name.side_effect = [
            [mock_creature_alive, mock_creature_dead],
            [mock_creature_alive],
        ]


if __name__ == "__main__":
    unittest.main()
