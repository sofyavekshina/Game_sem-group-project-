# import unittest
# from unittest.mock import MagicMock, patch
# from math import sqrt
# from random import random
# from datetime import datetime, timedelta
# from baselogic.math import Vector2, Vector2Int
# from baselogic.scene import Scene, SceneManager, GameObjectList
# from baselogic.colliders import Collider
# from units.units import (
#     AbstractProjectile,
#     AbstractUnit,
#     AbstractWeapon,
#     BaseWeapon,
#     ShootingBehaviour,
#     MovingBehaviour,
#     AbstractAi,
#     MushroomAi,
#     ProducingBehaviour,
#     Projectile,
#     BaseUnit,
#     dist,
#     try_get_key,
#     FPS
# )

# class TestAbstractClasses(unittest.TestCase):
#     def test_abstract_projectile(self):
#         with self.assertRaises(TypeError):
#             AbstractProjectile()

#     def test_abstract_unit(self):
#         with self.assertRaises(TypeError):
#             AbstractUnit(Vector2(0, 0))

#     def test_abstract_weapon(self):
#         with self.assertRaises(TypeError):
#             AbstractWeapon()

# class TestBaseWeapon(unittest.TestCase):
#     @patch('baselogic.scene.Scene')
#     @patch('baselogic.scene.SceneManager')
#     def setUp(self, mock_scene, mock_scene_manager):
#         self.weapon = BaseWeapon(
#             damage=10,
#             precision=5,
#             path="weapon.png",
#             z_index=1,
#             size=Vector2(10, 10),
#             speed=5,
#             tags={"projectile", "test"}
#         )
#         self.scene_mock = mock_scene
#         self.scene_manager_mock = mock_scene_manager
#         self.scene_manager_mock.current_scene = self.scene_mock
#         self.scene_manager_mock.current_scene.objects = GameObjectList()

#     @patch('units.units.SceneManager')
#     def test_shoot(self, mock_scene_manager):
#         mock_scene_manager.return_value = self.scene_manager_mock
#         position = Vector2(0, 0)
#         aim = Vector2(10, 0)
        
#         self.weapon.shoot(position, aim, True)
        
#         self.assertEqual(len(self.scene_manager_mock.current_scene.objects), 1)
#         projectile = self.scene_manager_mock.current_scene.objects[0]
#         self.assertIsInstance(projectile, Projectile)
#         self.assertEqual(projectile.position, position)

#     @patch('units.units.randint')
#     @patch('units.units.SceneManager')
#     def test_shoot_with_precision(self, mock_scene_manager, mock_randint):
#         mock_scene_manager.return_value = self.scene_manager_mock
#         mock_randint.return_value = 2  # Фиксируем случайное значение для теста
#         position = Vector2(0, 0)
#         aim = Vector2(10, 0)
        
#         self.weapon.shoot_with_precision(position, aim, True)
        
#         self.assertEqual(len(self.scene_manager_mock.current_scene.objects), 1)
#         projectile = self.scene_manager_mock.current_scene.objects[0]
#         self.assertNotEqual(projectile._Projectile__aim, aim)  # Проверяем, что aim изменился

# # class TestProjectile(unittest.TestCase):
# #     def setUp(self):
# #         collider = Collider(Vector2(0, 0), Vector2(10, 10), 1)
# #         self.projectile = Projectile(
# #             path="projectile.png",
# #             pos=Vector2(0, 0),
# #             scale=1.0,
# #             z_index=1,
# #             collider=collider,
# #             is_active=True,
# #             color=None,
# #             aim=Vector2(100, 0),
# #             distance=100,
# #             damage=10,
# #             hit_probability=0.8,
# #             speed=5,
# #             tags={"test"},
# #             shoot_type=True
# #         )

# #     def test_init(self):
# #         self.assertEqual(self.projectile.position, Vector2(0, 0))
# #         self.assertEqual(self.projectile._Projectile__damage, 10)
# #         self.assertTrue("good" in self.projectile.tags)

# #     def test_hit(self):
# #         enemy = MagicMock(spec=AbstractUnit)
# #         with patch('random.random', return_value=0.5):  # Всегда попадаем
# #             self.projectile.hit(enemy)
# #             enemy.change_hp.assert_called_with(-10)

# #     def test_miss(self):
# #         enemy = MagicMock(spec=AbstractUnit)
# #         with patch('random.random', return_value=0.9):  # Всегда промахиваемся
# #             self.projectile.hit(enemy)
# #             enemy.change_hp.assert_not_called()

# #     def test_on_collision_enter(self):
# #         good_unit = MagicMock(spec=AbstractUnit)
# #         good_unit.tags = {"unit", "good"}
        
# #         bad_unit = MagicMock(spec=AbstractUnit)
# #         bad_unit.tags = {"unit", "bad"}
        
# #         # Проектиль "хороший", должен сработать только с "плохим" юнитом
# #         self.projectile.on_collision_enter(bad_unit)
# #         bad_unit.change_hp.assert_called()
        
# #         self.projectile.on_collision_enter(good_unit)
# #         good_unit.change_hp.assert_not_called()

# # class TestBaseUnit(unittest.TestCase):
# #     def setUp(self):
# #         collider = Collider(Vector2(0, 0), Vector2(10, 10), 1)
# #         self.unit = BaseUnit(
# #             path="unit.png",
# #             pos=Vector2(0, 0),
# #             scale=1.0,
# #             z_index=1,
# #             collider=collider,
# #             is_active=True,
# #             color=None,
# #             hp=100,
# #             name="test_unit"
# #         )

# #     def test_change_hp(self):
# #         self.unit.change_hp(-10)
# #         self.assertEqual(self.unit.get_hp(), 90)
        
# #         # Проверка смерти при hp <= 0
# #         with patch.object(self.unit, 'kill') as mock_kill:
# #             self.unit.change_hp(-100)
# #             mock_kill.assert_called()

# #     def test_kill(self):
# #         self.unit.kill()
# #         self.assertTrue("delete" in self.unit.tags)

# # class TestMovingBehaviour(unittest.TestCase):
# #     def setUp(self):
# #         self.behaviour = MovingBehaviour()
# #         self.unit = MagicMock(spec=AbstractUnit)
# #         self.unit.position = Vector2(0, 0)
# #         self.unit.speed = 1

# #     @patch('units.abstract_unit.datetime')
# #     def test_action(self, mock_datetime):
# #         mock_now = datetime(2023, 1, 1)
# #         mock_datetime.now.return_value = mock_now
        
# #         result = self.behaviour.action(self.unit, Vector2Int(10, 10))
# #         self.assertEqual(result, "ok")
# #         self.assertEqual(self.behaviour.last_move[self.unit], mock_now)

# #     @patch('units.abstract_unit.datetime')
# #     def test_tick(self, mock_datetime):
# #         # Настроим поведение
# #         self.behaviour.path[self.unit] = [Vector2Int(0, 0), Vector2Int(1, 0), Vector2Int(2, 0)]
# #         self.behaviour.step_id[self.unit] = 0
# #         self.behaviour.last_move[self.unit] = datetime(2023, 1, 1)
        
# #         # Время еще не пришло
# #         mock_datetime.now.return_value = datetime(2023, 1, 1, 0, 0, 0, 500000)
# #         result = self.behaviour.tick(self.unit)
# #         self.assertEqual(result, "ok")
# #         self.assertEqual(self.unit.position, Vector2(0, 0))
        
# #         # Время пришло
# #         mock_datetime.now.return_value = datetime(2023, 1, 1, 0, 0, 1)
# #         result = self.behaviour.tick(self.unit)
# #         self.assertEqual(result, "ok")
# #         self.assertEqual(self.unit.position, Vector2(16, 0))  # 16 пикселей на клетку

# # class TestMushroomAi(unittest.TestCase):
# #     def setUp(self):
# #         self.ai = MushroomAi()
# #         self.unit = MagicMock(spec=AbstractUnit)
# #         self.unit.position = Vector2(0, 0)
# #         self.unit.is_aggresive = False

# #     @patch('units.abstract_unit.random')
# #     def test_action(self, mock_random):
# #         mock_random.return_value = 0.5  # Среднее значение
        
# #         self.ai.action(self.unit)
# #         self.assertIn(self.unit, self.ai.mood)
# #         self.assertIn(self.ai.mood[self.unit], ["standing", "walking"])

# #     def test_tick(self):
# #         self.ai.mood[self.unit] = "standing"
# #         self.ai.tick(self.unit)
# #         # Проверяем, что состояние могло измениться
# #         self.assertIn(self.ai.mood[self.unit], ["standing", "walking"])

# # class TestUtilityFunctions(unittest.TestCase):
# #     def test_dist(self):
# #         a = Vector2(0, 0)
# #         b = Vector2(3, 4)
# #         self.assertEqual(dist(a, b), 5)

# #     def test_try_get_key(self):
# #         d = {"a": 1, "b": 2}
# #         self.assertEqual(try_get_key(d, "a"), 1)
# #         self.assertIsNone(try_get_key(d, "c"))
# #         self.assertEqual(try_get_key(d, "c", "default"), "default")

# if __name__ == '__main__':
#     unittest.main() 