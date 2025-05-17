import unittest
from unittest.mock import patch, mock_open, MagicMock
import json
import os
import shutil
from ui.sound_manager import SoundManager


class TestSoundManager(unittest.TestCase):
    def setUp(self):
        # Патчим модули для изоляции тестов
        self.patcher = patch("builtins.print")
        self.mock_print = self.patcher.start()
        self.patcher_pr = patch("ui.sound_manager.pr")
        self.mock_pr = self.patcher_pr.start()

        self.patcher_os = patch("ui.sound_manager.os")
        self.mock_os = self.patcher_os.start()

        self.patcher_shutil = patch("ui.sound_manager.shutil")
        self.mock_shutil = self.patcher_shutil.start()

        # Настраиваем mock для os.path
        self.mock_os.path.exists.return_value = False
        self.mock_os.path.getsize.return_value = 100

        # Создаем экземпляр SoundManager для тестирования
        self.manager = SoundManager("test_settings.json")

    def tearDown(self):
        self.patcher_pr.stop()
        self.patcher_os.stop()
        self.patcher_shutil.stop()

    def test_initialization(self):
        """Тест инициализации менеджера"""
        self.assertEqual(self.manager.settings_file, "test_settings.json")
        self.assertEqual(self.manager.sounds, {})
        self.assertEqual(self.manager.music, {})
        self.assertIsInstance(self.manager.settings, dict)
        self.assertIn("sound_volume", self.manager.settings)
        self.assertIn("music_volume", self.manager.settings)
        self.assertIn("master_volume", self.manager.settings)
        self.assertIn("sound_enabled", self.manager.settings)
        self.assertIn("music_enabled", self.manager.settings)

    @patch(
        "builtins.open",
        new_callable=mock_open,
        read_data=json.dumps(
            {
                "sound_volume": 0.6,
                "music_volume": 0.4,
                "master_volume": 0.9,
                "sound_enabled": False,
                "music_enabled": True,
            }
        ),
    )
    def test_load_settings_success(self, mock_file):
        """Тест успешной загрузки настроек из файла"""
        self.mock_os.path.exists.return_value = True

        manager = SoundManager("test_settings.json")

        self.assertEqual(manager.settings["sound_volume"], 0.6)
        self.assertEqual(manager.settings["music_volume"], 0.4)
        self.assertEqual(manager.settings["master_volume"], 0.9)
        self.assertFalse(manager.settings["sound_enabled"])
        self.assertTrue(manager.settings["music_enabled"])

        # Проверяем, что apply_settings был вызван
        self.mock_pr.set_master_volume.assert_called_with(0.9)

    @patch("builtins.open", side_effect=json.JSONDecodeError("Error", "doc", 0))
    def test_load_settings_corrupted_file(self, mock_file):
        """Тест обработки поврежденного файла настроек"""
        self.mock_os.path.exists.return_value = True

        manager = SoundManager("test_settings.json")

        # Проверяем, что использованы настройки по умолчанию
        self.assertEqual(manager.settings["sound_volume"], 0.8)
        self.assertEqual(manager.settings["music_volume"], 0.5)
        self.assertEqual(manager.settings["master_volume"], 1.0)
        self.assertTrue(manager.settings["sound_enabled"])
        self.assertTrue(manager.settings["music_enabled"])

    @patch("builtins.open", new_callable=mock_open)
    def test_save_settings(self, mock_file):
        """Тест сохранения настроек в файл"""
        # Настраиваем моки
        self.mock_os.path.exists.return_value = True

        # Вызываем метод
        self.manager.save_settings()

        # Проверяем, что файл был открыт для записи
        mock_file.assert_called_once_with("test_settings.json.tmp", "w")

        # Проверяем, что была попытка создать резервную копию
        self.mock_shutil.copy2.assert_called_once_with(
            "test_settings.json", "test_settings.json.bak"
        )

        # Проверяем, что данные были записаны
        handle = mock_file()
        self.assertEqual(handle.write.call_count, 23)

    def test_apply_settings(self):
        """Тест применения настроек"""
        # Настраиваем тестовые данные
        self.manager.sounds = {"test_sound": MagicMock()}
        self.manager.music = {"test_music": MagicMock()}

        # Вызываем метод
        self.manager.apply_settings()

        # Проверяем вызовы
        self.assertEqual(self.mock_pr.set_master_volume.call_count, 2)
        self.mock_pr.set_sound_volume.assert_called_once()
        self.mock_pr.set_music_volume.assert_called_once()

    def test_load_sound(self):
        """Тест загрузки звука"""
        # Настраиваем моки
        test_sound = MagicMock()
        self.mock_pr.load_sound.return_value = test_sound

        # Вызываем метод
        result = self.manager.load_sound("test_sound", "test.wav")

        # Проверяем результаты
        self.assertEqual(result, test_sound)
        self.assertIn("test_sound", self.manager.sounds)
        self.mock_pr.set_sound_volume.assert_called_once_with(test_sound, 0.8)

    def test_play_sound(self):
        """Тест воспроизведения звука"""
        # Настраиваем тестовые данные
        test_sound = MagicMock()
        self.manager.sounds = {"test_sound": test_sound}
        self.manager.settings["sound_enabled"] = True

        # Вызываем метод
        self.manager.play_sound("test_sound")

        # Проверяем вызов
        self.mock_pr.play_sound.assert_called_once_with(test_sound)

    def test_play_sound_disabled(self):
        """Тест, что звук не воспроизводится, когда звуки отключены"""
        # Настраиваем тестовые данные
        test_sound = MagicMock()
        self.manager.sounds = {"test_sound": test_sound}
        self.manager.settings["sound_enabled"] = False

        # Вызываем метод
        self.manager.play_sound("test_sound")

        # Проверяем, что play_sound не вызывался
        self.mock_pr.play_sound.assert_not_called()

    def test_play_music(self):
        """Тест воспроизведения музыки"""
        # Настраиваем тестовые данные
        test_music = MagicMock()
        self.manager.music = {"test_music": test_music}
        self.manager.settings["music_enabled"] = True
        self.mock_pr.is_music_stream_playing.return_value = False

        # Вызываем метод
        self.manager.play_music("test_music")

        # Проверяем вызовы
        self.mock_pr.is_music_stream_playing.assert_called_once_with(test_music)
        self.mock_pr.play_music_stream.assert_called_once_with(test_music)

    def test_update_music(self):
        """Тест обновления музыки"""
        # Настраиваем тестовые данные
        test_music = MagicMock()
        self.manager.music = {"test_music": test_music}

        # Вызываем метод
        self.manager.update_music()

        # Проверяем вызов
        self.mock_pr.update_music_stream.assert_called_once_with(test_music)

    def test_stop_music(self):
        """Тест остановки музыки"""
        # Настраиваем тестовые данные
        test_music = MagicMock()
        self.manager.music = {"test_music": test_music}

        # Вызываем метод
        self.manager.stop_music("test_music")

        # Проверяем вызов
        self.mock_pr.stop_music_stream.assert_called_once_with(test_music)

    def test_set_volume_methods(self):
        """Тест методов установки громкости"""
        # Тестируем set_sound_volume
        self.manager.set_sound_volume(0.7)
        self.assertEqual(self.manager.settings["sound_volume"], 0.7)

        # Тестируем set_music_volume
        self.manager.set_music_volume(0.3)
        self.assertEqual(self.manager.settings["music_volume"], 0.3)

        # Тестируем set_master_volume
        self.manager.set_master_volume(0.9)
        self.assertEqual(self.manager.settings["master_volume"], 0.9)

        # Проверяем, что apply_settings вызывался каждый раз
        self.assertEqual(
            self.mock_pr.set_master_volume.call_count, 4
        )  # 1 раз в init и 3 раза здесь

    def test_toggle_methods(self):
        """Тест методов переключения звука/музыки"""
        # Исходные значения
        self.assertTrue(self.manager.settings["sound_enabled"])
        self.assertTrue(self.manager.settings["music_enabled"])

        # Тестируем toggle_sound без параметров
        self.manager.toggle_sound()
        self.assertFalse(self.manager.settings["sound_enabled"])

        # Тестируем toggle_sound с параметром
        self.manager.toggle_sound(True)
        self.assertTrue(self.manager.settings["sound_enabled"])

        # Тестируем toggle_music без параметров
        self.manager.toggle_music()
        self.assertFalse(self.manager.settings["music_enabled"])

        # Тестируем toggle_music с параметром
        self.manager.toggle_music(True)
        self.assertTrue(self.manager.settings["music_enabled"])

    def test_reset_settings(self):
        """Тест сброса настроек"""
        # Изменяем настройки
        self.manager.settings["sound_volume"] = 0.1
        self.manager.settings["music_volume"] = 0.1
        self.manager.settings["master_volume"] = 0.1
        self.manager.settings["sound_enabled"] = False
        self.manager.settings["music_enabled"] = False

        # Вызываем метод
        self.manager.reset_settings()

        # Проверяем, что настройки вернулись к значениям по умолчанию
        self.assertEqual(self.manager.settings["sound_volume"], 0.8)
        self.assertEqual(self.manager.settings["music_volume"], 0.5)
        self.assertEqual(self.manager.settings["master_volume"], 1.0)
        self.assertTrue(self.manager.settings["sound_enabled"])
        self.assertTrue(self.manager.settings["music_enabled"])

    def test_unload_resources(self):
        """Тест выгрузки ресурсов"""
        # Настраиваем тестовые данные
        test_sound = MagicMock()
        test_music = MagicMock()
        self.manager.sounds = {"test_sound": test_sound}
        self.manager.music = {"test_music": test_music}

        # Вызываем метод
        self.manager.unload_resources()

        # Проверяем вызовы
        self.mock_pr.unload_sound.assert_called_once_with(test_sound)
        self.mock_pr.unload_music_stream.assert_called_once_with(test_music)

        # Проверяем, что коллекции очищены
        self.assertEqual(self.manager.sounds, {})
        self.assertEqual(self.manager.music, {})

    def test_load_settings_with_backup(self):
        """Тест загрузки настроек с использованием резервной копии"""
        # Настраиваем моки для основного файла (ошибка)
        mock_file = mock_open()
        mock_file.side_effect = [
            json.JSONDecodeError("Error", "doc", 0),
            mock_open(
                read_data=json.dumps(
                    {
                        "sound_volume": 0.6,
                        "music_volume": 0.4,
                        "master_volume": 0.9,
                        "sound_enabled": False,
                        "music_enabled": True,
                    }
                )
            ).return_value,
        ]

        self.mock_os.path.exists.side_effect = [
            True,
            True,
        ]  # Основной файл и бэкап существуют

        with patch("builtins.open", mock_file):
            manager = SoundManager("test_settings.json")

            # Проверяем, что настройки загрузились из бэкапа
            self.assertEqual(manager.settings["sound_volume"], 0.6)
            self.assertEqual(manager.settings["music_volume"], 0.4)
            self.assertEqual(manager.settings["master_volume"], 0.9)
            self.assertFalse(manager.settings["sound_enabled"])
            self.assertTrue(manager.settings["music_enabled"])


if __name__ == "__main__":
    unittest.main()
