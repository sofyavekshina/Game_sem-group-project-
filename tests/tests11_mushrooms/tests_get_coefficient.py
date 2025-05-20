import unittest
from unittest.mock import patch, mock_open, MagicMock
from mushrooms.get_coefficient import probability_per_frame, File, request
import subprocess

class TestProbabilityPerFrame(unittest.TestCase):
    def test_probability_calculation(self):
        """Тест расчета вероятности на кадр"""
        # Проверка базового случая
        result = probability_per_frame(0.5, 1.0)
        self.assertAlmostEqual(result, 0.0228, places=4)
        
        # Вероятность 100% за 1 секунду
        result = probability_per_frame(1.0, 1.0)
        self.assertEqual(result, 1.0)
        
        # Вероятность 0% за любое время
        result = probability_per_frame(0.0, 10.0)
        self.assertEqual(result, 0.0)

class TestFile(unittest.TestCase):
    @patch('builtins.open', new_callable=mock_open)
    def setUp(self, mock_file):
        self.mock_file = mock_file
        self.file = File()

    def test_initialization(self):
        """Тест инициализации File"""
        # Проверяем, что файлы были открыты и очищены
        self.mock_file.assert_any_call("mushrooms/command.txt", 'w', encoding='utf-8')
        self.mock_file.assert_any_call("mushrooms/value.txt", 'w', encoding='utf-8')
        self.mock_file.assert_any_call("mushrooms/command.txt", 'a+', encoding='utf-8')
        self.mock_file.assert_any_call("mushrooms/value.txt", 'r+', encoding='utf-8')

    @patch('builtins.open', new_callable=mock_open, read_data="0.75\n")
    def test_read(self, mock_read):
        """Тест чтения из файла"""
        file = File()
        result = file.read()
        self.assertEqual(result, "0.75\n")

    def test_write(self):
        """Тест записи в файл"""
        test_data = "test command\n"
        self.file.write(test_data)
        self.mock_file().write.assert_called_once_with(test_data)
        self.mock_file().flush.assert_called_once()

class TestRequest(unittest.TestCase):
    @patch('mushrooms.get_coefficient.subprocess.Popen')
    @patch('mushrooms.get_coefficient.File')
    def test_request_start(self, mock_file, mock_popen):
        """Тест команды start"""
        result = request("start")
        self.assertIsNone(result)
        mock_file.assert_called_once()
        mock_popen.assert_called_once_with(
            ["./mushrooms/coefficient"], 
            stdout=subprocess.DEVNULL, 
            stderr=subprocess.DEVNULL
        )

    @patch('mushrooms.get_coefficient.subprocess.Popen')
    @patch('mushrooms.get_coefficient.File')
    def test_request_add(self, mock_popen, mock_file):
        """Тест команды add"""
        request("start")
        mock_file_instance = mock_file.return_value
        mock_file_instance.read.side_effect = ["\n", "0.42\n"]
        result = request("add", x=10)
        self.assertEqual(result, 1)
        mock_file_instance.write.assert_not_called()

    @patch('mushrooms.get_coefficient.subprocess.Popen')
    @patch('mushrooms.get_coefficient.File')
    def test_request_aggression(self, mock_popen, mock_file):
        """Тест команды aggression"""
        request("start")
        mock_file_instance = mock_file.return_value
        mock_file_instance.read.side_effect = ["", "0.85\n"]
        
        result = request("aggression", x=5, a=0.6)
        self.assertEqual(result, 1)
        mock_file_instance.write.assert_not_called()

    @patch('mushrooms.get_coefficient.subprocess.Popen')
    @patch('mushrooms.get_coefficient.File')
    def test_request_stop(self, mock_popen, mock_file):
        """Тест команды stop"""
        request("start")
        mock_file_instance = mock_file.return_value

        result = request("stop")
        self.assertIsNone(result)
        mock_file_instance.write.assert_not_called()


if __name__ == '__main__':
    unittest.main()