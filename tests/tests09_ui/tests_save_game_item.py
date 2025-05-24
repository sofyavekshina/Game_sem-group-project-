import unittest
from unittest.mock import MagicMock, patch
from baselogic.math import Vector2
from ui.save_game_item import SaveGameItem


class MockInt:
    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        return True

    def __gt__(self, other):
        return False


class TestSaveGameItem(unittest.TestCase):
    def setUp(self):
        """Настройка тестового окружения"""
        self.save_info = {
            "name": "Test Save",
            "date": "2023-01-01",
            "play_time": "01:30:00",
        }
        self.on_select_mock = MagicMock()
        self.item = SaveGameItem(
            x=100,
            y=200,
            width=300,
            height=100,
            save_info=self.save_info,
            on_select=self.on_select_mock,
        )

        # Патчим необходимые зависимости
        self.pr_patch = patch("ui.save_game_item.pr")
        self.mock_pr = self.pr_patch.start()

    def tearDown(self):
        """Очистка после тестов"""
        self.pr_patch.stop()

    def test_initialization(self):
        """Тестирование инициализации элемента"""
        self.assertEqual(self.item.x, 100)
        self.assertEqual(self.item.y, 200)
        self.assertEqual(self.item.original_y, 200)
        self.assertEqual(self.item.width, 300)
        self.assertEqual(self.item.height, 100)
        self.assertEqual(self.item.save_info, self.save_info)
        self.assertEqual(self.item.on_select, self.on_select_mock)
        self.assertEqual(len(self.item.stars), 15)
        self.assertFalse(self.item.hovered)
        self.assertFalse(self.item.pressed)

    def test_contains_point_inside(self):
        """Тестирование проверки точки внутри элемента"""
        pos = Vector2(150, 250)
        self.assertTrue(self.item.contains_point(pos))

    def test_contains_point_outside(self):
        """Тестирование проверки точки вне элемента"""
        pos = Vector2(50, 150)
        self.assertFalse(self.item.contains_point(pos))

    def test_on_click_inside(self):
        """Тестирование клика внутри элемента"""
        pos = Vector2(150, 250)
        result = self.item.on_click(pos)

        self.assertTrue(result)
        self.assertTrue(self.item.pressed)
        self.on_select_mock.assert_called_once_with(self.save_info)

    def test_on_click_outside(self):
        """Тестирование клика вне элемента"""
        pos = Vector2(50, 150)
        result = self.item.on_click(pos)

        self.assertFalse(result)
        self.assertFalse(self.item.pressed)
        self.on_select_mock.assert_not_called()

    @patch("ui.save_game_item.pr.get_frame_time")
    def test_update_hover(self, mock_frame_time):
        """Тестирование обновления при наведении"""
        mock_frame_time.return_value = 0.1
        mouse_pos = Vector2(150, 250)  # Внутри элемента

        self.item.update(mouse_pos)

        self.assertTrue(self.item.hovered)
        self.assertAlmostEqual(self.item.hover_animation_time, 0.5)  # 0.1 * 5.0

    @patch("ui.save_game_item.pr.get_frame_time")
    def test_update_unhover(self, mock_frame_time):
        """Тестирование обновления при уходе курсора"""
        mock_frame_time.return_value = 0.1
        self.item.hovered = True
        self.item.hover_animation_time = 1.0

        mouse_pos = Vector2(50, 150)  # Вне элемента
        self.item.update(mouse_pos)

        self.assertFalse(self.item.hovered)
        self.assertAlmostEqual(self.item.hover_animation_time, 0.5)  # 1.0 - 0.1 * 5.0

    @patch("ui.save_game_item.pr.draw_rectangle")
    @patch("ui.save_game_item.pr.draw_rectangle_lines")
    @patch("ui.save_game_item.pr.draw_circle")
    @patch("ui.save_game_item.pr.draw_text")
    def test_draw(self, mock_text, mock_circle, mock_lines, mock_rect):
        """Тестирование отрисовки элемента"""
        self.item.draw()

        # Проверяем основные вызовы отрисовки
        mock_rect.assert_called()  # Фон элемента
        mock_circle.assert_called()  # Звезды
        mock_lines.assert_called()  # Рамка
        mock_text.assert_called()  # Текст

    @patch("ui.save_game_item.pr.draw_rectangle")
    @patch("ui.save_game_item.pr.draw_rectangle_lines")
    @patch("ui.save_game_item.pr.draw_circle")
    @patch("ui.save_game_item.pr.draw_text")
    def test_draw_hovered(self, mock_text, mock_circle, mock_lines, mock_rect):
        """Тестирование отрисовки при наведении"""
        self.item.hovered = True
        self.item.hover_animation_time = 1.0

        self.item.draw()

        # Проверяем, что эффекты наведения применены
        args, _ = mock_rect.call_args
        self.assertGreater(
            args[1], self.item.bg_color[3]
        )  # Проверяем увеличение прозрачности


if __name__ == "__main__":
    unittest.main()
