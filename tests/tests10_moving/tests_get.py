# import unittest
# from unittest.mock import patch, mock_open, MagicMock
# import subprocess
# from moving.get import File, request
# from baselogic.math import Vector2Int


# class TestFile(unittest.TestCase):
#     @patch("builtins.open", new_callable=mock_open)
#     def setUp(self, mock_file):
#         self.mock_file = mock_file
#         self.file = File()

#     def test_initialization(self):
#         """Тест инициализации File"""
#         self.mock_file().write.assert_not_called()

#     @patch("builtins.open", new_callable=mock_open, read_data="10 20\n")
#     def test_read_coordinate(self, mock_read):
#         """Тест чтения координаты из файла"""
#         result = self.file.read_coordinate()
#         self.assertEqual(str(result), str(Vector2Int(10, 20)))
#         mock_read.assert_called_with("moving/path.txt", "r+", encoding="utf-8")

#     @patch("builtins.open", new_callable=mock_open, read_data="-1\n")
#     def test_read_coordinate_error(self, mock_read):
#         """Тест чтения ошибочной координаты"""
#         result = self.file.read_coordinate()
#         self.assertEqual(result, -1)

#     @patch("builtins.open", new_callable=mock_open, read_data="1 2\n3 4\nend\n")
#     def test_read_path(self, mock_read):
#         """Тест чтения пути из файла"""
#         result = self.file.read_path()
#         self.assertEqual(
#             [str(vector) for vector in result],
#             [str(Vector2Int(1, 2)), str(Vector2Int(3, 4))],
#         )
#         mock_read.assert_called_with("moving/path.txt", "r+", encoding="utf-8")

#     @patch("builtins.open", new_callable=mock_open, read_data="-1\nend\n")
#     def test_read_path_error(self, mock_read):
#         """Тест чтения ошибочного пути"""
#         result = self.file.read_path()
#         self.assertEqual(result, [-1])

#     def test_write_command(self):
#         """Тест записи команды в файл"""
#         self.file.write_command("test command\n")
#         self.mock_file().write.assert_called_with("test command\n")

#     @patch("builtins.open", new_callable=mock_open)
#     def test_write_map(self, mock_map_open):
#         """Тест записи карты проходимости"""
#         mock_scene = MagicMock()
#         mock_field = MagicMock()
#         mock_field.get_map.return_value = [[1, 0], [1, 1]]
#         mock_field.field_size = Vector2Int(2, 2)
#         mock_scene.objects.get_first_by_name.return_value = mock_field

#         self.file.write_map(mock_scene)

#         mock_map_open.assert_called_with(
#             "moving/passability_map.txt", "r+", encoding="utf-8"
#         )
#         handle = mock_map_open()
#         handle.write.assert_any_call("2 2\n")


# class TestRequest(unittest.TestCase):
#     @patch("moving.get.subprocess.Popen")
#     @patch("moving.get.File")
#     def test1_request_start(self, mock_file, mock_popen):
#         """Тест команды start"""
#         result = request("start")
#         self.assertIsNone(result)
#         mock_file.assert_called_once()
#         mock_popen.assert_called_once_with(
#             ["./moving/pathfinding"],
#             stdout=subprocess.DEVNULL,
#             stderr=subprocess.DEVNULL,
#         )

#     @patch("moving.get.File")
#     def test2_request_new(self, mock_file):
#         """Тест команды new"""
#         mock_file_instance = mock_file.return_value
#         mock_scene = MagicMock()
#         request("start")
#         result = request("new", scene=mock_scene)
#         self.assertIsNone(result)
#         mock_file_instance.write_map.assert_called_once_with(mock_scene)
#         mock_file_instance.write_command.assert_called_once_with("new\n")

#     @patch("moving.get.File")
#     def test3_request_path_valid(self, mock_file):
#         """Тест команды path с валидными координатами"""
#         mock_file_instance = mock_file.return_value
#         mock_file_instance.read_path.return_value = [Vector2Int(1, 1), Vector2Int(2, 2)]
#         request("start")
#         result = request(
#             "path",
#             start=Vector2Int(0, 0),
#             finish=Vector2Int(5, 5),
#             field_size=Vector2Int(10, 10),
#         )

#         self.assertEqual(
#             [str(vector) for vector in result],
#             [str(Vector2Int(1, 1)), str(Vector2Int(2, 2))],
#         )
#         mock_file_instance.write_command.assert_called_once_with("path 0 0 5 5\n")

#     @patch("moving.get.File")
#     def test4_request_path_invalid(self, mock_file):
#         """Тест команды path с невалидными координатами"""
#         test_cases = [
#             (Vector2Int(-1, 0), Vector2Int(5, 5)),
#             (Vector2Int(0, 0), Vector2Int(11, 5)),
#             (Vector2Int(0, 0), Vector2Int(5, 11)),
#         ]
#         request("start")
#         for start, finish in test_cases:
#             with self.subTest(start=start, finish=finish):
#                 result = request(
#                     "path", start=start, finish=finish, field_size=Vector2Int(10, 10)
#                 )
#                 self.assertEqual(result, [-1])
#                 mock_file.return_value.write_command.assert_not_called()

#     @patch("moving.get.File")
#     def test5_request_finish_valid(self, mock_file):
#         """Тест команды finish с валидными координатами"""
#         mock_file_instance = mock_file.return_value
#         mock_file_instance.read_coordinate.return_value = Vector2Int(3, 3)
#         request("start")
#         result = request(
#             "finish", start=Vector2Int(0, 0), field_size=Vector2Int(10, 10)
#         )

#         self.assertEqual(str(result), str(Vector2Int(3, 3)))
#         mock_file_instance.write_command.assert_called_once_with("finish 0 0\n")

#     @patch("moving.get.File")
#     def test6_request_stop(self, mock_file):
#         """Тест команды stop"""
#         mock_file_instance = mock_file.return_value
#         request("start")
#         result = request("stop")
#         self.assertIsNone(result)
#         mock_file_instance.write_command.assert_called_once_with("stop\n")


# if __name__ == "__main__":
#     unittest.main()
