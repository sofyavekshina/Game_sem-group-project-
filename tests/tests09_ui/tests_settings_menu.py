import unittest
from unittest.mock import MagicMock, patch
from ui.settings_menu import Slider, Toggle, SettingsMenu
from baselogic.math import Vector2


class TestSlider(unittest.TestCase):
    def setUp(self):
        self.callback = MagicMock()
        self.slider = Slider(100, 100, 200, 20, 0, 1, 0.5, self.callback, "Test Slider")

    def test_initialization(self):
        self.assertEqual(self.slider.x, 100)
        self.assertEqual(self.slider.y, 100)
        self.assertEqual(self.slider.width, 200)
        self.assertEqual(self.slider.height, 20)
        self.assertEqual(self.slider.min_value, 0)
        self.assertEqual(self.slider.max_value, 1)
        self.assertEqual(self.slider.value, 0.5)
        self.assertEqual(self.slider.label, "Test Slider")

    def test_value_setter(self):
        self.slider.value = 0.75
        self.assertEqual(self.slider.value, 0.75)
        self.callback.assert_called_once_with(0.75)

        self.slider.value = 1.5
        self.assertEqual(self.slider.value, 1.0)
        self.slider.value = -0.5
        self.assertEqual(self.slider.value, 0.0)

    def test_contains_point(self):
        self.assertTrue(self.slider.contains_point(Vector2(200, 100)))
        self.assertTrue(self.slider.contains_point(Vector2(150, 100)))
        self.assertFalse(self.slider.contains_point(Vector2(50, 50)))

    def test_on_click(self):
        self.assertTrue(self.slider.on_click(Vector2(200, 100)))
        self.assertTrue(self.slider.dragging)

        self.assertTrue(self.slider.on_click(Vector2(150, 100)))
        self.assertTrue(self.slider.dragging)
        self.assertTrue(abs(self.slider.value - 0.25) <= 0.1)

        self.assertFalse(self.slider.on_click(Vector2(50, 50)))

    def test_on_drag(self):
        self.slider.dragging = True
        self.slider.on_drag(Vector2(150, 100))
        self.assertTrue(abs(self.slider.value - 0.25) <= 0.1)

    def test_on_release(self):
        self.slider.dragging = True
        self.slider.on_release()
        self.assertFalse(self.slider.dragging)


class TestToggle(unittest.TestCase):
    def setUp(self):
        self.callback = MagicMock()
        self.toggle = Toggle(100, 100, 60, 30, True, self.callback, "Test Toggle")

    def test_initialization(self):
        self.assertEqual(self.toggle.x, 100)
        self.assertEqual(self.toggle.y, 100)
        self.assertEqual(self.toggle.width, 60)
        self.assertEqual(self.toggle.height, 30)
        self.assertTrue(self.toggle.value)
        self.assertEqual(self.toggle.label, "Test Toggle")

    def test_value_setter(self):
        self.toggle.value = False
        self.assertFalse(self.toggle.value)
        self.assertTrue(self.toggle.animating)
        self.callback.assert_called_once_with(False)

    def test_contains_point(self):
        self.assertTrue(self.toggle.contains_point(Vector2(110, 115)))
        self.assertFalse(self.toggle.contains_point(Vector2(50, 50)))

    def test_on_click(self):
        self.assertTrue(self.toggle.on_click(Vector2(110, 115)))
        self.assertFalse(self.toggle.value)

        self.assertFalse(self.toggle.on_click(Vector2(50, 50)))


class TestSettingsMenu(unittest.TestCase):
    @patch("builtins.print")
    def setUp(self, mock_print):
        self.sound_manager = MagicMock()
        self.sound_manager.get_settings.return_value = {
            "sound_volume": 0.7,
            "music_volume": 0.5,
            "master_volume": 0.8,
            "sounds_enabled": True,
            "music_enabled": True,
        }
        self.settings_menu = SettingsMenu(800, 600, self.sound_manager)

    def test_initialization(self):
        self.assertEqual(self.settings_menu.screen_width, 800)
        self.assertEqual(self.settings_menu.screen_height, 600)
        self.assertEqual(self.settings_menu.sound_manager, self.sound_manager)
        self.assertGreater(len(self.settings_menu.scene.uiobjects), 0)
        self.assertEqual(len(self.settings_menu.stars), 50)

    def test_volume_slider_callbacks(self):
        self.settings_menu.on_sound_volume_change(0.7)
        self.sound_manager.set_sound_volume.assert_called_once_with(0.7)

        self.settings_menu.on_music_volume_change(0.5)
        self.sound_manager.set_music_volume.assert_called_once_with(0.5)

        self.settings_menu.on_master_volume_change(0.8)
        self.sound_manager.set_master_volume.assert_called_once_with(0.8)

    def test_toggle_callbacks(self):
        self.settings_menu.on_sound_toggle(False)
        self.sound_manager.toggle_sound.assert_called_once_with(False)

        self.settings_menu.on_music_toggle(True)
        self.sound_manager.toggle_music.assert_called_once_with(True)

    @patch("builtins.print")
    def test_reset_settings(self, mock_print):
        self.settings_menu.reset_settings()

        self.sound_manager.reset_settings.assert_called_once()
        self.assertEqual(self.settings_menu.sound_volume_slider.value, 0.7)
        self.assertEqual(self.settings_menu.music_volume_slider.value, 0.5)
        self.assertEqual(self.settings_menu.master_volume_slider.value, 0.8)
        self.assertTrue(self.settings_menu.sound_toggle.value)
        self.assertTrue(self.settings_menu.music_toggle.value)

    @patch("pyray.is_mouse_button_down")
    def test_on_click(self, mock_mouse_down):
        self.settings_menu.sound_volume_slider.on_click = MagicMock(return_value=True)
        self.assertTrue(self.settings_menu.on_click(Vector2(100, 100)))

        button = next(
            obj
            for obj in self.settings_menu.scene.uiobjects
            if hasattr(obj, "ui_element")
        )
        button.collider.contains_point = MagicMock(return_value=True)
        button.ui_element.on_click = MagicMock(return_value=True)
        self.assertTrue(self.settings_menu.on_click(Vector2(200, 200)))

    @patch("pyray.get_frame_time")
    def test_update(self, mock_frame_time):
        mock_frame_time.return_value = 0.016  # ~60 FPS
        mouse_pos = Vector2(100, 100)
        self.settings_menu.update(mouse_pos)

        self.assertFalse(self.settings_menu.sound_volume_slider.hovered)
        self.assertGreater(self.settings_menu.title["animation_time"], 0)

        self.assertGreater(self.settings_menu.stars[0]["y"], 0)

    @patch("pyray.draw_text")
    @patch("pyray.draw_rectangle")
    @patch("pyray.draw_circle")
    @patch("pyray.clear_background")
    @patch("ui.settings_menu.Slider.draw")
    @patch("ui.settings_menu.Toggle.draw")
    @patch("ui.abstract_ui.UIContainer.draw")
    def test_draw(
        self,
        mock_circle,
        mock_rect,
        mock_text,
        mock_clear,
        mock_slider,
        mock_toggle,
        mock_ui,
    ):
        self.settings_menu.draw()

        self.assertLessEqual(mock_circle.call_count, len(self.settings_menu.stars))
        self.assertGreater(mock_text.call_count, 0)
        self.assertGreater(mock_rect.call_count, 0)

    @patch("builtins.print")
    def test_add_button_with_gameobject(self, mock_print):
        initial_count = len(self.settings_menu.scene.uiobjects)
        button = MagicMock()
        button.to_game_object.return_value = MagicMock()

        self.settings_menu._add_button_with_gameobject(button, "test_button", 10)

        self.assertEqual(len(self.settings_menu.scene.uiobjects), initial_count)
        self.assertEqual(len(self.settings_menu.elements), initial_count + 2)
        button.to_game_object.assert_called()


if __name__ == "__main__":
    unittest.main()
