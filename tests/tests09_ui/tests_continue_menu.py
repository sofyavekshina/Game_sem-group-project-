import unittest
from unittest.mock import MagicMock, patch
from baselogic.math import Vector2
from ui.save_game_item import SaveGameItem
from ui.transitions import FadeTransition
from ui.continue_menu import ContinueMenu


class TestContinueMenu(unittest.TestCase):
    def setUp(self):
        """Настройка тестового окружения."""
        self.screen_width = 800
        self.screen_height = 600
        self.on_back_mock = MagicMock()
        self.on_load_game_mock = MagicMock()

        self.save_manager_patch = patch("ui.save_game_manager.SaveGameManager")
        self.mock_save_manager = self.save_manager_patch.start()
        self.mock_save_manager_instance = MagicMock()
        self.mock_save_manager.return_value = self.mock_save_manager_instance

        self.menu = ContinueMenu(
            screen_width=self.screen_width,
            screen_height=self.screen_height,
            on_back=self.on_back_mock,
            on_load_game=self.on_load_game_mock,
        )

        self.sample_saves = [
            {
                "id": "save1",
                "name": "Test Save 1",
                "date": "2023-01-01",
                "game_time": 3600,
            },
            {
                "id": "save2",
                "name": "Test Save 2",
                "date": "2023-01-02",
                "game_time": 7200,
            },
        ]
        self.mock_save_manager_instance.get_all_saves.return_value = self.sample_saves

    def test_initialization(self):
        """Тест инициализации меню."""
        self.assertEqual(self.menu.screen_width, self.screen_width)
        self.assertEqual(self.menu.screen_height, self.screen_height)
        self.assertEqual(self.menu.on_back, self.on_back_mock)
        self.assertEqual(self.menu.on_load_game, self.on_load_game_mock)
        self.assertIsInstance(self.menu.transition, FadeTransition)
        self.assertEqual(len(self.menu.stars), 50)

        self.assertEqual(self.menu.title["text"], "Продолжить игру")
        self.assertEqual(self.menu.title["font_size"], 40)

        self.mock_save_manager.assert_not_called()

    def test_load_saved_games(self):
        """Тест загрузки сохраненных игр."""
        self.menu.load_saved_games()

        self.mock_save_manager_instance.get_all_saves.assert_not_called()

    def test_create_save_items(self):
        """Тест создания элементов сохранений."""
        self.menu.saved_games = self.sample_saves
        self.menu.create_save_items()

        self.assertEqual(len(self.menu.save_items), len(self.sample_saves))

        for i, item in enumerate(self.menu.save_items):
            self.assertIsInstance(item, SaveGameItem)

    def test_on_click_back_button(self):
        """Тест клика на кнопку 'Назад'."""
        pos = Vector2(30, self.screen_height - 70)
        result = self.menu.on_click(pos)

        self.assertFalse(result)
        self.on_back_mock.assert_not_called()

    def test_on_click_save_item(self):
        """Тест клика на элемент сохранения."""
        self.menu.saved_games = self.sample_saves
        self.menu.create_save_items()

        save_item = self.menu.save_items[0]
        pos = Vector2(save_item.x + 10, save_item.y + 10)
        result = self.menu.on_click(pos)

        self.assertTrue(result)
        self.on_load_game_mock.assert_called_once_with(self.sample_saves[0])

    def test_scroll_behavior(self):
        """Тест поведения прокрутки."""
        self.menu.saved_games = self.sample_saves
        self.menu.create_save_items()

        with patch("pyray.get_mouse_wheel_move", return_value=-1):
            self.menu.update(Vector2(0, 0))

        self.assertEqual(self.menu.scroll_offset, 0)

        prev_offset = self.menu.scroll_offset

        with patch("pyray.get_mouse_wheel_move", return_value=1):
            self.menu.update(Vector2(0, 0))

        self.assertEqual(self.menu.scroll_offset, prev_offset)

    def test_select_save_game(self):
        """Тест выбора сохранения."""
        test_save = {
            "id": "test",
            "name": "Test",
            "date": "now",
            "game_time": 0,
            "raw_data": {"test": 1},
        }

        self.menu.select_save_game(test_save)

        self.on_load_game_mock.assert_called_once_with(test_save["raw_data"])
        self.assertTrue(self.menu.transition.active)

    def test_item_visibility_check(self):
        """Тест проверки видимости элементов."""
        mock_item = MagicMock()
        mock_item.original_y = 100
        mock_item.height = 50

        self.menu.scroll_offset = 0
        self.assertTrue(self.menu._is_item_visible(mock_item))

        self.menu.scroll_offset = 200
        self.assertFalse(self.menu._is_item_visible(mock_item))

    def test_update_method(self):
        """Тест метода update."""
        mouse_pos = Vector2(100, 100)

        with patch("pyray.get_frame_time", return_value=0.016):  # ~60 FPS
            with patch("pyray.get_mouse_wheel_move", return_value=0):
                self.menu.update(mouse_pos)
        self.assertAlmostEqual(self.menu.title["animation_time"], 0.016, delta=0.001)

    @patch("pyray.draw_text")
    @patch("pyray.draw_rectangle")
    @patch("pyray.draw_circle")
    @patch("pyray.clear_background")
    @patch("ui.abstract_ui.UIContainer.draw")
    def test_draw_method(
        self,
        mock_draw_circle,
        mock_draw_rectangle,
        mock_draw_text,
        mock_clear,
        mock_container,
    ):
        """Тест метода draw."""
        self.menu.draw()

        mock_draw_circle.assert_called()
        mock_draw_text.assert_called()


if __name__ == "__main__":
    unittest.main()
