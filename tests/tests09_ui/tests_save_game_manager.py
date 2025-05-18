import unittest
from unittest.mock import patch, mock_open
import os
import json
from ui.save_game_manager import SaveGameManager


class TestSaveGameManager(unittest.TestCase):
    def setUp(self):
        """Настройка тестового окружения"""
        self.patcher = patch("builtins.print")
        self.mock_print = self.patcher.start()
        self.saves_dir = "test_saves"
        self.manager = SaveGameManager(self.saves_dir)

        # Тестовые данные
        self.test_save_id = "test_save_1"
        self.test_game_data = {
            "player": {"name": "Test Player", "level": 5},
            "game_time": 3600,
        }
        self.test_save_content = {
            "id": self.test_save_id,
            "timestamp": 1234567890,
            "date": "01.01.2023 12:00",
            "name": "Test Save",
            **self.test_game_data,
        }

    def tearDown(self):
        """Очистка после тестов"""
        # Удаляем тестовую директорию, если она существует
        if os.path.exists(self.saves_dir):
            for file in os.listdir(self.saves_dir):
                os.remove(os.path.join(self.saves_dir, file))
            os.rmdir(self.saves_dir)

    @patch("os.makedirs")
    def test_initialization(self, mock_makedirs):
        """Тестирование инициализации менеджера"""
        manager = SaveGameManager("new_saves_dir")
        self.assertEqual(manager.saves_dir, "new_saves_dir")
        mock_makedirs.assert_called_once_with("new_saves_dir")

    @patch("os.listdir")
    @patch(
        "builtins.open",
        new_callable=mock_open,
        read_data=json.dumps({"id": "test", "timestamp": 123, "date": "01.01.2023"}),
    )
    def test_get_all_saves(self, mock_open_file, mock_listdir):
        """Тестирование получения списка сохранений"""
        mock_listdir.return_value = ["save1.json", "save2.json"]

        saves = self.manager.get_all_saves()

        self.assertEqual(len(saves), 2)
        self.assertEqual(saves[0]["id"], "test")
        mock_listdir.assert_called_once_with(self.saves_dir)

    @patch("os.path.exists")
    @patch(
        "builtins.open",
        new_callable=mock_open,
        read_data=json.dumps({"id": "test", "player": {"name": "Test"}}),
    )
    def test_load_save_success(self, mock_open_file, mock_exists):
        """Тестирование успешной загрузки сохранения"""
        mock_exists.return_value = True

        result = self.manager.load_save(self.test_save_id)

        self.assertEqual(result["id"], "test")
        mock_exists.assert_called_once_with(
            os.path.join(self.saves_dir, f"{self.test_save_id}.json")
        )

    @patch("os.path.exists")
    def test_load_save_not_found(self, mock_exists):
        """Тестирование загрузки несуществующего сохранения"""
        mock_exists.return_value = False

        result = self.manager.load_save("nonexistent")

        self.assertIsNone(result)

    @patch("os.path.exists")
    @patch("builtins.open", side_effect=IOError("Test error"))
    def test_load_save_error(self, mock_open_file, mock_exists):
        """Тестирование ошибки при загрузке сохранения"""
        mock_exists.return_value = True

        result = self.manager.load_save(self.test_save_id)

        self.assertIsNone(result)

    @patch("os.path.exists")
    @patch("builtins.open", new_callable=mock_open)
    @patch("json.dump")
    def test_save_game_success(self, mock_json_dump, mock_open_file, mock_exists):
        """Тестирование успешного сохранения игры"""
        mock_exists.return_value = True

        result = self.manager.save_game(self.test_save_id, self.test_game_data)

        self.assertTrue(result)
        mock_json_dump.assert_called_once()
        mock_open_file.assert_called_once_with(
            os.path.join(self.saves_dir, f"{self.test_save_id}.json"), "w"
        )

    @patch("os.path.exists")
    @patch("builtins.open", side_effect=IOError("Test error"))
    def test_save_game_error(self, mock_open_file, mock_exists):
        """Тестирование ошибки при сохранении игры"""
        mock_exists.return_value = True

        result = self.manager.save_game(self.test_save_id, self.test_game_data)

        self.assertFalse(result)

    @patch("os.path.exists")
    @patch("os.remove")
    def test_delete_save_success(self, mock_remove, mock_exists):
        """Тестирование успешного удаления сохранения"""
        mock_exists.return_value = True

        result = self.manager.delete_save(self.test_save_id)

        self.assertTrue(result)
        mock_remove.assert_called_once_with(
            os.path.join(self.saves_dir, f"{self.test_save_id}.json")
        )

    @patch("os.path.exists")
    def test_delete_save_not_found(self, mock_exists):
        """Тестирование удаления несуществующего сохранения"""
        mock_exists.return_value = False

        result = self.manager.delete_save("nonexistent")

        self.assertFalse(result)

    @patch("os.path.exists")
    @patch("os.remove", side_effect=IOError("Test error"))
    def test_delete_save_error(self, mock_remove, mock_exists):
        """Тестирование ошибки при удалении сохранения"""
        mock_exists.return_value = True

        result = self.manager.delete_save(self.test_save_id)

        self.assertFalse(result)

    @patch.object(SaveGameManager, "save_game")
    def test_create_test_saves(self, mock_save_game):
        """Тестирование создания тестовых сохранений"""
        mock_save_game.return_value = True

        result = self.manager.create_test_saves(2)

        self.assertEqual(len(result), 2)
        self.assertEqual(mock_save_game.call_count, 2)
        self.assertEqual(result[0]["player"]["name"], "Игрок 1")
        self.assertEqual(result[1]["player"]["name"], "Игрок 2")

    def test_format_game_time(self):
        """Тестирование форматирования времени игры"""
        # Тест с часами и минутами
        self.assertEqual(
            self.manager.format_game_time(5430),  # 1 час 30 минут 30 секунд
            "1 ч 30 мин",
        )

        # Тест только с минутами
        self.assertEqual(
            self.manager.format_game_time(125), "2 мин"  # 2 минуты 5 секунд
        )

        # Тест с нулевым временем
        self.assertEqual(self.manager.format_game_time(0), "0 мин")


if __name__ == "__main__":
    unittest.main()
