import unittest
from unittest.mock import patch, MagicMock
from baselogic.utils import CameraMover
from baselogic.math import Vector2
import pyray


class TestCameraMover(unittest.TestCase):
    @patch("baselogic.utils.SceneManager")
    @patch("baselogic.utils.FPSmanager")
    @patch("baselogic.utils.pyray")
    def setUp(self, mock_pyray, mock_fps, mock_scene):
        # Настраиваем моки
        self.mock_pyray = mock_pyray
        self.mock_fps = mock_fps.return_value
        self.mock_scene = mock_scene.return_value

        # Мокируем камеру
        self.mock_camera = MagicMock()
        self.mock_camera.position = Vector2(0, 0)
        self.mock_camera.size = Vector2(800, 600)
        self.mock_camera.scale = 1.0
        self.mock_scene.current_scene.camera = self.mock_camera

        # Мокируем FPSmanager
        self.mock_fps.get_deltatime.return_value = 0.016  # ~60 FPS

        # Создаем тестовый объект
        self.camera_mover = CameraMover(
            speed=1000.0,
            min_bound=Vector2(0, 0),
            max_bound=Vector2(1600, 1600),
            scale_speed=1.1,
            min_scale=0.5,
            max_scale=2.0,
        )

        # Вызываем start для инициализации
        self.camera_mover.start()

    def test_initialization(self):
        """Тест инициализации CameraMover"""
        self.assertEqual(self.camera_mover.speed, 1000.0)
        self.assertEqual(str(self.camera_mover.min_bound), str(Vector2(0, 0)))
        self.assertEqual(str(self.camera_mover.max_bound), str(Vector2(1600, 1600)))
        self.assertEqual(self.camera_mover.scale_speed, 1.1)
        self.assertEqual(self.camera_mover.min_scale, 0.5)
        self.assertEqual(self.camera_mover.max_scale, 2.0)
        self.assertEqual(len(self.camera_mover.keyboard_events), 4)

    def test_start(self):
        """Тест метода start"""
        self.assertEqual(self.camera_mover.camera, self.mock_camera)
        self.assertEqual(
            str(self.camera_mover.camera_center), str(Vector2(400, 300))
        )  # (800*1)/2, (600*1)/2

    def test_move_within_bounds(self):
        """Тест перемещения камеры в пределах границ"""
        # Двигаем вправо (D key)
        self.camera_mover.move(Vector2(1, 0))

        # Проверяем, что камера обновила свою позицию
        expected_camera_pos = Vector2(0, 0)  # (size/scale)/2
        self.assertEqual(str(self.mock_camera.position), str(expected_camera_pos))

    def test_move_out_of_bounds(self):
        """Тест перемещения камеры за границы"""
        # Устанавливаем камеру у правой границы
        self.camera_mover.camera_center = Vector2(1590, 300)

        # Пытаемся двигать дальше вправо
        self.camera_mover.move(Vector2(1, 0))

        # Должны остаться на границе
        self.assertEqual(self.camera_mover.camera_center.x, 1600)

        # Теперь у левой границы
        self.camera_mover.camera_center = Vector2(10, 300)
        self.camera_mover.move(Vector2(-1, 0))
        self.assertEqual(self.camera_mover.camera_center.x, 0)

    def test_change_scale_in_bounds(self):
        """Тест изменения масштаба в пределах границ"""
        # Увеличиваем масштаб (колесо мыши вверх)
        self.mock_pyray.get_mouse_wheel_move.return_value = 1
        self.camera_mover.update()

        # Проверяем новый масштаб: 1.0 * (1.1^1) = 1.0
        self.assertEqual(self.mock_camera.scale, 1.0)

        # Уменьшаем масштаб (колесо мыши вниз)
        self.mock_pyray.get_mouse_wheel_move.return_value = -1
        self.camera_mover.update()

        # Проверяем новый масштаб: 1.1 * (1.1^-1) ≈ 1.0
        self.assertAlmostEqual(self.mock_camera.scale, 1.0)

    def test_change_scale_out_of_bounds(self):
        """Тест изменения масштаба за границы"""
        # Устанавливаем минимальный масштаб
        self.mock_camera.scale = 0.5
        self.camera_mover.change_scale(-1)  # Пытаемся уменьшить еще

        # Должны остаться на минимальном масштабе
        self.assertEqual(self.mock_camera.scale, 0.5)

        # Устанавливаем максимальный масштаб
        self.mock_camera.scale = 2.0
        self.camera_mover.change_scale(1)  # Пытаемся увеличить еще

        # Должны остаться на максимальном масштабе
        self.assertEqual(self.mock_camera.scale, 2.0)

    def test_keyboard_controls(self):
        """Тест управления с клавиатуры"""
        # Имитируем нажатие клавиши W (движение вверх)
        self.mock_pyray.is_key_down.side_effect = (
            lambda key: key == pyray.KeyboardKey.KEY_W
        )

        self.camera_mover.update()

        # Проверяем новую позицию: 300 + (0/-1 * 1000 * 0.016) = 300
        expected_pos = Vector2(400, 300)
        self.assertEqual(str(self.camera_mover.camera_center), str(expected_pos))

    def test_camera_position_update_on_scale(self):
        """Тест обновления позиции камеры при изменении масштаба"""
        # Изначальная позиция камеры
        self.mock_camera.position = Vector2(100, 100)
        self.mock_camera.scale = 1.0
        self.camera_mover.camera_center = Vector2(500, 400)  # position + (size/2)

        # Меняем масштаб
        self.camera_mover.change_scale(1)  # Увеличиваем

        # Проверяем, что позиция камеры пересчитана правильно
        expected_center = Vector2(500, 400)
        new_size = Vector2(800, 600) / self.mock_camera.scale
        expected_position = expected_center - new_size / 2
        self.assertEqual(str(self.mock_camera.position), str(expected_position))


if __name__ == "__main__":
    unittest.main()
