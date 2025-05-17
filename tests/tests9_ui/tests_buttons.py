import unittest
from unittest.mock import MagicMock, patch
import pyray as pr
from baselogic.math import Vector2

# Импортируем тестируемый класс
from ui.buttons import Button  # Предполагаем, что код находится в ui/button.py


class TestButton(unittest.TestCase):
    def setUp(self):
        """Настройка тестового окружения"""
        self.patcher = patch("builtins.print")
        self.mock_print = self.patcher.start()
        self.callback_mock = MagicMock()
        self.button = Button(
            x=100,
            y=100,
            width=200,
            height=50,
            text="Test Button",
            font_size=20,
            callback=self.callback_mock,
            text_color=(255, 255, 255, 255),
            border_color=(100, 100, 100, 255),
            background_color=(50, 50, 50, 255),
            hover_color=(70, 70, 70, 255),
        )

    @patch("ui.buttons.pr")
    def test_initialization(self, mock_pr):
        """Проверяем корректность инициализации кнопки"""
        self.assertEqual(self.button.x, 100)
        self.assertEqual(self.button.y, 100)
        self.assertEqual(self.button.width, 200)
        self.assertEqual(self.button.height, 50)
        self.assertEqual(self.button.text, "Test Button")
        self.assertEqual(self.button.font_size, 20)
        self.assertEqual(self.button.text_color, (255, 255, 255, 255))
        self.assertEqual(self.button.border_color, (100, 100, 100, 255))
        self.assertEqual(self.button.background_color, (50, 50, 50, 255))
        self.assertEqual(self.button.hover_color, (70, 70, 70, 255))
        self.assertFalse(self.button.hovered)
        self.assertFalse(self.button.pressed)

    @patch("baselogic.colliders.check_collision_force")
    def test_contains_point(self, mock_collision):
        """Проверяем метод contains_point"""
        mock_collision.return_value = True
        pos = Vector2(150, 125)
        result = self.button.contains_point(pos)
        self.assertTrue(result)
        mock_collision.assert_called_once()

    @patch("baselogic.colliders.check_collision_force")
    def test_on_click_inside(self, mock_collision):
        """Проверяем обработку клика внутри кнопки"""
        mock_collision.return_value = True
        pos = Vector2(150, 125)

        with patch("ui.sound_manager.SoundManager") as mock_sound_manager:
            result = self.button.on_click(pos)

            self.assertTrue(result)
            self.assertTrue(self.button.pressed)
            self.callback_mock.assert_called_once()
            mock_sound_manager.assert_not_called()  # По умолчанию use_sound_manager = False

    @patch("baselogic.colliders.check_collision_force")
    def test_on_click_outside(self, mock_collision):
        """Проверяем обработку клика вне кнопки"""
        mock_collision.return_value = False
        pos = Vector2(50, 50)
        result = self.button.on_click(pos)

        self.assertFalse(result)
        self.assertFalse(self.button.pressed)
        self.callback_mock.assert_not_called()

    @patch("ui.buttons.pr.get_frame_time")
    @patch("baselogic.colliders.check_collision_force")
    def test_update_hover(self, mock_collision, mock_frame_time):
        """Проверяем обновление состояния при наведении"""
        mock_collision.return_value = True
        mock_frame_time.return_value = 0.1
        mouse_pos = Vector2(150, 125)

        self.button.update(mouse_pos)

        self.assertTrue(self.button.hovered)
        self.assertAlmostEqual(self.button.hover_animation_time, 0.5)  # 0.1 * 5.0

    @patch("ui.buttons.pr.get_frame_time")
    @patch("baselogic.colliders.check_collision_force")
    def test_update_unhover(self, mock_collision, mock_frame_time):
        """Проверяем обновление состояния при уходе курсора"""
        mock_collision.return_value = False
        mock_frame_time.return_value = 0.1
        self.button.hovered = True
        self.button.hover_animation_time = 1.0

        mouse_pos = Vector2(50, 50)
        self.button.update(mouse_pos)

        self.assertFalse(self.button.hovered)
        self.assertAlmostEqual(self.button.hover_animation_time, 0.5)  # 1.0 - 0.1 * 5.0

    @patch("pyray.draw_rectangle")
    @patch("pyray.draw_rectangle_lines")
    @patch("pyray.draw_text")
    @patch("pyray.measure_text")
    @patch("pyray.Color")
    def test_draw(
        self, mock_color, mock_measure, mock_draw_text, mock_draw_lines, mock_draw_rect
    ):
        """Проверяем отрисовку кнопки"""
        mock_measure.return_value = 100  # Ширина текста

        # Настраиваем кнопку для теста
        self.button.hovered = True
        self.button.hover_animation_time = 1.0

        self.button.draw()

        # Проверяем вызовы отрисовки
        mock_draw_rect.assert_called()  # Фон кнопки
        mock_draw_lines.assert_called()  # Граница кнопки
        mock_draw_text.assert_called()  # Текст кнопки
        mock_color.assert_called()  # Создание цвета

    # @patch("pyray.draw_rectangle")
    # @patch("pyray.draw_rectangle_lines")
    # @patch("pyray.draw_text")
    # def test_draw_pressed(self, mock_draw_text, mock_draw_lines, mock_draw_rect):
    #     """Проверяем отрисовку нажатой кнопки"""
    #     self.button.pressed = True
    #     self.button.draw()

    #     # Проверяем, что цвет фона изменился для нажатой кнопки
    #     args, kwargs = mock_draw_rect.call_args
    #     self.assertEqual(args[4].r, 20)  # 50 - 30 = 20 (из кода)

    # @patch("pyray.draw_rectangle")
    # @patch("pyray.draw_rectangle_lines")
    # @patch("pyray.draw_text")
    # def test_draw_no_background(self, mock_draw_text, mock_draw_lines, mock_draw_rect):
    #     """Проверяем отрисовку кнопки без фона"""
    #     self.button.background_color = None
    #     self.button.draw()

    #     # Проверяем, что прямоугольник фона не рисуется
    #     for call_args in mock_draw_rect.call_args_list:
    #         if len(call_args[0]) >= 5 and isinstance(call_args[0][4], pr.Color):
    #             self.assertGreaterEqual(call_args[0][4].a, 50)  # Проверяем прозрачность

    @patch("ui.buttons.SoundManager")
    @patch("baselogic.colliders.check_collision_force")
    def test_sound_effects(self, mock_collision, mock_sound_manager):
        """Проверяем воспроизведение звуковых эффектов"""
        # Включаем sound manager для этого теста
        with patch("ui.buttons.use_sound_manager", True):
            mock_collision.return_value = True
            mock_instance = mock_sound_manager.return_value

            # Тестируем звук наведения
            mouse_pos = Vector2(150, 125)
            self.button.update(mouse_pos)
            mock_instance.play_sound.assert_called_with("button_hover")

            # Тестируем звук клика
            self.button.on_click(mouse_pos)
            mock_instance.play_sound.assert_called_with("button_click")

    @patch("ui.buttons.SoundManager")
    @patch("baselogic.colliders.check_collision_force")
    def test_sound_effects_error_handling(self, mock_collision, mock_sound_manager):
        """Проверяем обработку ошибок звуковых эффектов"""
        with patch("ui.buttons.use_sound_manager", True), patch(
            "builtins.print"
        ) as mock_print:
            mock_collision.return_value = True
            mock_instance = mock_sound_manager.return_value
            mock_instance.play_sound.side_effect = Exception("Sound error")

            # Должны обработаться без падения
            mouse_pos = Vector2(150, 125)
            self.button.update(mouse_pos)
            self.button.on_click(mouse_pos)

            mock_print.assert_called()


if __name__ == "__main__":
    unittest.main()
