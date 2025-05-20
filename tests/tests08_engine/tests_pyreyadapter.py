"""Тестирование файла preengine.py"""

import unittest
import pyray

from unittest.mock import patch
from engine.pyreyadapter import PyRayAdapter


class TestPyRayAdapter(unittest.TestCase):
    """Тестирование класса PyRayAdapter"""

    def setUp(self):
        """Код, выполняемый перед каждым тестом"""

        self.adapter: PyRayAdapter = PyRayAdapter()

    @patch("pyray.Color")
    def test01_convert_color(self, mock_color):
        """Тестирование метода _convert_color"""

        mock_color.return_value = [0, 0, 0, 0]
        color: list[int] = [0, 0, 0, 0]
        self.assertTrue(
            pyray.Color(0, 0, 0, 0) == self.adapter._convert_color(color=color),
            "Неправильный ответ на тесте 1, в методе convert_color (PyRayAdapter)",
        )

    @patch("pyray.Color")
    def test02_convert_color(self, mock_color):
        """Тестирование метода _convert_color"""

        mock_color.return_value = [255, 255, 255, 255]
        color: list[int] = [255, 255, 255, 255]
        self.assertTrue(
            pyray.Color(255, 255, 255, 255) == self.adapter._convert_color(color=color),
            "Неправильный ответ на тесте 2, в методе convert_color (PyRayAdapter)",
        )

    @patch("pyray.init_window")
    def test03_init_window(self, mock_init_window):
        """Тестирование метода init_window"""

        self.adapter.init_window(100, 100, "net")
        mock_init_window.assert_called_once()

    @patch("pyray.init_window")
    def test04_init_window(self, mock_init_window):
        """Тестирование метода init_window"""

        self.adapter.init_window(10, 10, "da")
        mock_init_window.assert_called_once()

    @patch("pyray.window_should_close")
    def test05_window_should_close(self, mock_init_window):
        """Тестирование метода window_should_close"""

        mock_init_window.return_value = True
        self.assertTrue(
            self.adapter.window_should_close(),
            "Неправильный ответ на тесте 5, в методе window_should_close (PyRayAdapter)",
        )

    @patch("pyray.window_should_close")
    def test06_window_should_close(self, mock_init_window):
        """Тестирование метода window_should_close"""

        mock_init_window.return_value = False
        self.assertFalse(
            self.adapter.window_should_close(),
            "Неправильный ответ на тесте 6, в методе window_should_close (PyRayAdapter)",
        )

    @patch("pyray.close_window")
    def test07_close_window(self, mock_close_window):
        """Тестирование метода close_window"""

        self.adapter.close_window()
        mock_close_window.assert_called_once()

    @patch("pyray.is_window_ready")
    def test08_is_window_ready(self, mock_is_window_ready):
        """Тестирование метода is_window_ready"""

        mock_is_window_ready.return_value = True
        self.assertTrue(
            self.adapter.is_window_ready(),
            "Неправильный ответ на тесте 8, в методе is_window_ready (PyRayAdapter)",
        )

    @patch("pyray.is_window_ready")
    def test09_is_window_ready(self, mock_is_window_ready):
        """Тестирование метода is_window_ready"""

        mock_is_window_ready.return_value = False
        self.assertFalse(
            self.adapter.is_window_ready(),
            "Неправильный ответ на тесте 9, в методе is_window_ready (PyRayAdapter)",
        )

    @patch("pyray.is_window_fullscreen")
    def test10_is_window_fullscreen(self, mock_is_window_fullscreen):
        """Тестирование метода is_window_fullscreen"""

        mock_is_window_fullscreen.return_value = True
        self.assertTrue(
            self.adapter.is_window_fullscreen(),
            "Неправильный ответ на тесте 10, в методе is_window_fullscreen (PyRayAdapter)",
        )

    @patch("pyray.is_window_fullscreen")
    def test11_is_window_fullscreen(self, mock_is_window_fullscreen):
        """Тестирование метода is_window_fullscreen"""

        mock_is_window_fullscreen.return_value = False
        self.assertFalse(
            self.adapter.is_window_fullscreen(),
            "Неправильный ответ на тесте 11, в методе is_window_fullscreen (PyRayAdapter)",
        )

    @patch("pyray.is_window_hidden")
    def test12_is_window_hidden(self, mock_is_window_hidden):
        """Тестирование метода is_window_hidden"""

        mock_is_window_hidden.return_value = True
        self.assertTrue(
            self.adapter.is_window_hidden(),
            "Неправильный ответ на тесте 12, в методе is_window_hidden (PyRayAdapter)",
        )

    @patch("pyray.is_window_hidden")
    def test13_is_window_hidden(self, mock_is_window_hidden):
        """Тестирование метода is_window_hidden"""

        mock_is_window_hidden.return_value = False
        self.assertFalse(
            self.adapter.is_window_hidden(),
            "Неправильный ответ на тесте 13, в методе is_window_hidden (PyRayAdapter)",
        )

    @patch("pyray.is_window_minimized")
    def test14_is_window_minimized(self, mock_is_window_minimized):
        """Тестирование метода is_window_minimized"""

        mock_is_window_minimized.return_value = True
        self.assertTrue(
            self.adapter.is_window_minimized(),
            "Неправильный ответ на тесте 14, в методе is_window_minimized (PyRayAdapter)",
        )

    @patch("pyray.is_window_minimized")
    def test15_is_window_minimized(self, mock_is_window_minimized):
        """Тестирование метода is_window_minimized"""

        mock_is_window_minimized.return_value = False
        self.assertFalse(
            self.adapter.is_window_minimized(),
            "Неправильный ответ на тесте 15, в методе is_window_minimized (PyRayAdapter)",
        )

    @patch("pyray.is_window_maximized")
    def test16_is_window_maximized(self, mock_is_window_maximized):
        """Тестирование метода is_window_maximized"""

        mock_is_window_maximized.return_value = True
        self.assertTrue(
            self.adapter.is_window_maximized(),
            "Неправильный ответ на тесте 16, в методе is_window_maximized (PyRayAdapter)",
        )

    @patch("pyray.is_window_maximized")
    def test17_is_window_maximized(self, mock_is_window_maximized):
        """Тестирование метода is_window_maximized"""

        mock_is_window_maximized.return_value = False
        self.assertFalse(
            self.adapter.is_window_maximized(),
            "Неправильный ответ на тесте 17, в методе is_window_maximized (PyRayAdapter)",
        )

    @patch("pyray.is_window_focused")
    def test18_is_window_focused(self, mock_is_window_focused):
        """Тестирование метода is_window_focused"""

        mock_is_window_focused.return_value = True
        self.assertTrue(
            self.adapter.is_window_focused(),
            "Неправильный ответ на тесте 18, в методе is_window_focused (PyRayAdapter)",
        )

    @patch("pyray.is_window_focused")
    def test19_is_window_focused(self, mock_is_window_focused):
        """Тестирование метода is_window_focused"""

        mock_is_window_focused.return_value = False
        self.assertFalse(
            self.adapter.is_window_focused(),
            "Неправильный ответ на тесте 19, в методе is_window_focused (PyRayAdapter)",
        )

    @patch("pyray.is_window_resized")
    def test20_is_window_resized(self, mock_is_window_resized):
        """Тестирование метода is_window_resized"""

        mock_is_window_resized.return_value = True
        self.assertTrue(
            self.adapter.is_window_resized(),
            "Неправильный ответ на тесте 20, в методе is_window_resized (PyRayAdapter)",
        )

    @patch("pyray.is_window_resized")
    def test21_is_window_resized(self, mock_is_window_resized):
        """Тестирование метода is_window_resized"""

        mock_is_window_resized.return_value = False
        self.assertFalse(
            self.adapter.is_window_resized(),
            "Неправильный ответ на тесте 21, в методе is_window_resized (PyRayAdapter)",
        )

    @patch("pyray.set_window_title")
    def test22_set_window_title(self, mock_set_window_title):
        """Тестирование метода set_window_title"""

        self.adapter.set_window_title("net")
        mock_set_window_title.assert_called_once()

    @patch("pyray.set_window_title")
    def test23_set_window_title(self, mock_set_window_title):
        """Тестирование метода set_window_title"""

        self.adapter.set_window_title("da")
        mock_set_window_title.assert_called_once()

    @patch("pyray.set_window_position")
    def test24_set_window_position(self, mock_set_window_position):
        """Тестирование метода set_window_position"""

        self.adapter.set_window_position(10, 10)
        mock_set_window_position.assert_called_once()

    @patch("pyray.set_window_position")
    def test25_set_window_position(self, mock_set_window_position):
        """Тестирование метода set_window_position"""

        self.adapter.set_window_position(5, 5)
        mock_set_window_position.assert_called_once()

    @patch("pyray.set_window_size")
    def test26_set_window_size(self, mock_set_window_size):
        """Тестирование метода set_window_size"""

        self.adapter.set_window_size(10, 10)
        mock_set_window_size.assert_called_once()

    @patch("pyray.set_window_size")
    def test27_set_window_size(self, mock_set_window_size):
        """Тестирование метода set_window_size"""

        self.adapter.set_window_size(5, 5)
        mock_set_window_size.assert_called_once()

    @patch("pyray.get_window_position")
    @patch("pyray.get_window_scale_dpi")
    @patch("pyray.get_screen_width")
    @patch("pyray.get_screen_height")
    def test28_getters(
        self,
        mock_get_window_position,
        mock_get_window_scale_dpi,
        mock_get_screen_width,
        mock_get_screen_height,
    ):
        """Тестирование методов get"""

        mock_get_window_position.return_value = pyray.Vector2(10, 10)
        mock_get_window_scale_dpi.return_value = pyray.Vector2(10, 10)
        mock_get_screen_width.return_value = 10
        mock_get_screen_height.return_value = 10
        self.assertFalse(
            self.adapter.get_window_position() == pyray.Vector2(10, 10)
            and self.adapter.get_window_scale_dpi() == pyray.Vector2(10, 10)
            and self.adapter.get_screen_width() == 10
            and self.adapter.get_screen_height() == 10,
            "Неправильный ответ на тесте 28, в методах get (PyRayAdapter)",
        )

    @patch("pyray.get_window_position")
    @patch("pyray.get_window_scale_dpi")
    @patch("pyray.get_screen_width")
    @patch("pyray.get_screen_height")
    def test29_getters(
        self,
        mock_get_window_position,
        mock_get_window_scale_dpi,
        mock_get_screen_width,
        mock_get_screen_height,
    ):
        """Тестирование методов get"""

        mock_get_window_position.return_value = pyray.Vector2(5, 5)
        mock_get_window_scale_dpi.return_value = pyray.Vector2(5, 5)
        mock_get_screen_width.return_value = 5
        mock_get_screen_height.return_value = 5
        self.assertFalse(
            self.adapter.get_window_position() == pyray.Vector2(5, 5)
            and self.adapter.get_window_scale_dpi() == pyray.Vector2(5, 5)
            and self.adapter.get_screen_width() == 5
            and self.adapter.get_screen_height() == 5,
            "Неправильный ответ на тесте 29, в методах get (PyRayAdapter)",
        )

    @patch("pyray.begin_drawing")
    @patch("pyray.end_drawing")
    @patch("pyray.clear_background")
    def test30_draw(self, mock_begin_drawing, mock_end_drawing, mock_clear_background):
        """Тестирование методов drawind"""

        self.adapter.begin_drawing()
        self.adapter.end_drawing()
        self.adapter.clear_background(pyray.BLACK)
        mock_begin_drawing.assert_called_once()
        mock_end_drawing.assert_called_once()
        mock_clear_background.assert_called_once()

    @patch("pyray.draw_pixel")
    @patch("pyray.draw_line")
    @patch("pyray.draw_line_ex")
    @patch("pyray.draw_circle")
    @patch("pyray.draw_circle_lines")
    def test31_draw(
        self,
        mock_draw_pixel,
        mock_draw_line,
        mock_draw_line_thickness,
        mock_draw_circle,
        mock_draw_circle_lines,
    ):
        """Тестирование методов draw"""

        self.adapter.draw_pixel(5, 5, pyray.WHITE)
        self.adapter.draw_line(5, 5, 10, 10, pyray.GREEN)
        self.adapter.draw_line_thickness(5, 5, 10, 10, 10, pyray.GREEN)
        self.adapter.draw_circle(5, 5, 5, pyray.RED)
        self.adapter.draw_circle_lines(5, 5, 5, pyray.BLUE)
        mock_draw_pixel.assert_called_once()
        mock_draw_line.assert_called_once()
        mock_draw_line_thickness.assert_called_once()
        mock_draw_circle.assert_called_once()
        mock_draw_circle_lines.assert_called_once()

    @patch("pyray.draw_ellipse")
    @patch("pyray.draw_ellipse_lines")
    @patch("pyray.draw_ring")
    @patch("pyray.draw_ring_lines")
    @patch("pyray.draw_rectangle")
    def test32_draw(
        self,
        mock_draw_ellipse,
        mock_draw_ellipse_lines,
        mock_draw_ring,
        mock_draw_ring_lines,
        mock_draw_rectangle,
    ):
        """Тестирование методов draw"""

        self.adapter.draw_ellipse(5, 5, 5, 5, pyray.WHITE)
        self.adapter.draw_ellipse_lines(5, 5, 10, 10, pyray.GREEN)
        self.adapter.draw_ring(5, 5, 10, 10, 10, 5, 5, pyray.GREEN)
        self.adapter.draw_ring_lines(5, 5, 10, 10, 10, 5, 5, pyray.GREEN)
        self.adapter.draw_rectangle(5, 5, 5, 5, pyray.BLUE)
        mock_draw_ellipse.assert_called_once()
        mock_draw_ellipse_lines.assert_called_once()
        mock_draw_ring.assert_called_once()
        mock_draw_ring_lines.assert_called_once()
        mock_draw_rectangle.assert_called_once()

    @patch("pyray.draw_rectangle_lines")
    @patch("pyray.draw_rectangle_rounded")
    @patch("pyray.draw_rectangle_rounded_lines")
    @patch("pyray.draw_triangle")
    @patch("pyray.draw_triangle_lines")
    def test33_draw(
        self,
        mock_draw_rectangle_lines,
        mock_draw_rectangle_rounded,
        mock_draw_rectangle_rounded_lines,
        mock_draw_triangle,
        mock_draw_triangle_lines,
    ):
        """Тестирование методов draw"""

        self.adapter.draw_rectangle_lines(5, 5, 5, 5, pyray.WHITE)
        self.adapter.draw_rectangle_rounded(5, 5, 10, 10, 10, 10, pyray.GREEN)
        self.adapter.draw_rectangle_rounded_lines(5, 5, 10, 10, 10, 5, 5, pyray.GREEN)
        self.adapter.draw_triangle(0, 0, 5, 5, 10, 10, pyray.GREEN)
        self.adapter.draw_triangle_lines(0, 0, 5, 5, 10, 10, pyray.BLUE)
        mock_draw_rectangle_lines.assert_called_once()
        mock_draw_rectangle_rounded.assert_called_once()
        mock_draw_rectangle_rounded_lines.assert_called_once()
        mock_draw_triangle.assert_called_once()
        mock_draw_triangle_lines.assert_called_once()

    @patch("pyray.draw_poly")
    @patch("pyray.draw_poly_lines")
    @patch("pyray.draw_text")
    @patch("pyray.measure_text")
    def test34_draw(
        self, mock_draw_poly, mock_draw_poly_lines, mock_draw_text, mock_measure_text
    ):
        """Тестирование методов draw"""

        mock_measure_text.return_value = 10
        self.adapter.draw_poly(5, 5, 5, 5, 90, pyray.WHITE)
        self.adapter.draw_poly_lines(5, 5, 10, 10, 10, pyray.GREEN)
        self.adapter.draw_text("test", 5, 10, 10, pyray.GREEN)
        self.adapter.draw_text_centered("text", 0, 5, 5, pyray.BLUE)
        mock_draw_poly.assert_called()
        mock_draw_poly_lines.assert_called()
        mock_draw_text.assert_called()
        mock_measure_text.assert_called()

    @patch("pyray.load_texture")
    @patch("pyray.unload_texture")
    @patch("pyray.draw_texture")
    @patch("pyray.draw_texture_ex")
    @patch("pyray.draw_texture_rec")
    def test35_draw(
        self,
        mock_load_texture,
        mock_unload_texture,
        mock_draw_texture,
        mock_draw_texture_ex,
        mock_draw_texture_rec,
    ):
        """Тестирование методов texture"""

        self.adapter.load_texture(r"tests\apple.png")
        self.adapter.unload_texture("texture")
        self.adapter.draw_texture("texture", 10, 10, pyray.YELLOW)
        self.adapter.draw_texture_ex("texture", 10, 10, 90, 2, pyray.BLACK)
        self.adapter.draw_texture_rec("texture", 10, 10, 10, pyray.GREEN)
        mock_load_texture.assert_called_once()
        mock_unload_texture.assert_called_once()
        mock_draw_texture.assert_called_once()
        mock_draw_texture_ex.assert_called_once()
        mock_draw_texture_rec.assert_called_once()

    @patch("pyray.load_image")
    @patch("pyray.unload_image")
    @patch("pyray.load_texture_from_image")
    def test36_draw(self, mock_load_image, mock_unload_image, mock_image_to_texture):
        """Тестирование методов image"""

        self.adapter.load_image(r"tests\apple.png")
        self.adapter.unload_image("texture")
        self.adapter.image_to_texture("texture")
        mock_load_image.assert_called_once()
        mock_unload_image.assert_called_once()
        mock_image_to_texture.assert_called_once()
        with self.assertRaises(
            AttributeError,
            msg="Неправильный ответ на тесте 36, в методах get (PyRayAdapter)",
        ):
            self.adapter.get_texture_width("texture")
            self.adapter.get_texture_height("texture")


if __name__ == "__main__":
    unittest.main()
