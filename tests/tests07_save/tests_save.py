import unittest
from unittest.mock import patch, mock_open, MagicMock
from save.save import SaveManager
import pickle

class TestSaveManager(unittest.TestCase):
    @patch('builtins.open', new_callable=mock_open)
    @patch('pickle.dump')
    def test_save_scene(self, mock_pickle_dump, mock_file):
        """Тест сохранения сцены"""
        # Создаем тестовые данные
        test_scene = MagicMock()
        save_manager = SaveManager("test_save.pkl")
        
        # Вызываем метод сохранения
        save_manager.save_scene(test_scene)
        
        # Проверяем вызовы
        mock_file.assert_called_once_with("test_save.pkl", "wb")
        mock_pickle_dump.assert_called_once_with(test_scene, mock_file())

    @patch('builtins.open', new_callable=mock_open, read_data=b"test_data")
    @patch('pickle.load')
    def test_load_scene(self, mock_pickle_load, mock_file):
        """Тест загрузки сцены"""
        # Настраиваем mock для pickle.load
        expected_scene = MagicMock()
        mock_pickle_load.return_value = expected_scene
        
        save_manager = SaveManager("test_save.pkl")
        
        # Вызываем метод загрузки
        result = save_manager.load_scene()
        
        # Проверяем вызовы и результат
        mock_file.assert_called_once_with("test_save.pkl", "rb")
        mock_pickle_load.assert_called_once_with(mock_file())
        self.assertEqual(result, expected_scene)

    @patch('builtins.open', side_effect=FileNotFoundError)
    def test_load_scene_file_not_found(self, mock_file):
        """Тест загрузки при отсутствии файла сохранения"""
        save_manager = SaveManager("nonexistent.pkl")
        
        with self.assertRaises(FileNotFoundError):
            save_manager.load_scene()

    @patch('builtins.open', new_callable=mock_open)
    @patch('pickle.dump', side_effect=PermissionError)
    def test_save_scene_permission_error(self, mock_pickle_dump, mock_file):
        """Тест ошибки при сохранении (нет прав)"""
        save_manager = SaveManager("test_save.pkl")
        test_scene = MagicMock()
        
        with self.assertRaises(PermissionError):
            save_manager.save_scene(test_scene)

    @patch('builtins.open', new_callable=mock_open, read_data=b"corrupted_data")
    @patch('pickle.load', side_effect=pickle.UnpicklingError)
    def test_load_corrupted_save(self, mock_pickle_load, mock_file):
        """Тест загрузки поврежденного файла сохранения"""
        save_manager = SaveManager("corrupted.pkl")
        
        with self.assertRaises(pickle.UnpicklingError):
            save_manager.load_scene()

    @patch('builtins.open', new_callable=mock_open)
    @patch('pickle.dump')
    def test_save_with_different_filename(self, mock_pickle_dump, mock_file):
        """Тест сохранения с указанием другого имени файла"""
        test_scene = MagicMock()
        save_manager = SaveManager("custom_save.pkl")
        
        save_manager.save_scene(test_scene)
        
        mock_file.assert_called_once_with("custom_save.pkl", "wb")
        mock_pickle_dump.assert_called_once_with(test_scene, mock_file())

if __name__ == '__main__':
    unittest.main()