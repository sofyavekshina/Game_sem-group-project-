'''Адаптер pyray'''
#from preengine import * <- Олег?! кто так делает????
import pyray
from engine.preengine import PREngine

class PyRayAdapter(PREngine):
    '''Адаптер pyray'''
    def _convert_color(self, color):
        return pyray.Color(color[0], color[1], color[2], color[3])

    def init_window(self, width, height, title):
        pyray.init_window(width, height, title)

    def window_should_close(self):
        return pyray.window_should_close()

    def close_window(self):
        pyray.close_window()

    def is_window_ready(self):
        return pyray.is_window_ready()

    def is_window_fullscreen(self):
        return pyray.is_window_fullscreen()

    def is_window_hidden(self):
        return pyray.is_window_hidden()

    def is_window_minimized(self):
        return pyray.is_window_minimized()

    def is_window_maximized(self):
        return pyray.is_window_maximized()

    def is_window_focused(self):
        return pyray.is_window_focused()

    def is_window_resized(self):
        return pyray.is_window_resized()

    def set_window_title(self, title):
        pyray.set_window_title(title)

    def set_window_position(self, x, y):
        pyray.set_window_position(x, y)

    def set_window_size(self, width, height):
        pyray.set_window_size(width, height)

    def get_window_position(self):
        return pyray.get_window_position()

    def get_window_scale_dpi(self):
        return pyray.get_window_scale_dpi()

    def get_screen_width(self):
        return pyray.get_screen_width()

    def get_screen_height(self):
        return pyray.get_screen_height()

    def begin_drawing(self):
        pyray.begin_drawing()

    def end_drawing(self):
        pyray.end_drawing()

    def clear_background(self, color):
        pyray.clear_background(self._convert_color(color))

    def draw_pixel(self, x, y, color):
        pyray.draw_pixel(x, y, self._convert_color(color))

    def draw_line(self, start_x, start_y, end_x, end_y, color):
        pyray.draw_line(start_x, start_y, end_x, end_y, self._convert_color(color))

    def draw_line_thickness(self, start_x, start_y, end_x, end_y, thickness, color):
        pyray.draw_line_ex(
            pyray.Vector2(start_x, start_y),
            pyray.Vector2(end_x, end_y),
            thickness,
            self._convert_color(color)
        )

    def draw_circle(self, x, y, radius, color):
        pyray.draw_circle(x, y, radius, self._convert_color(color))

    def draw_circle_lines(self, x, y, radius, color):
        pyray.draw_circle_lines(x, y, radius, self._convert_color(color))

    def draw_ellipse(self, x, y, width, height, color):
        pyray.draw_ellipse(x, y, width, height, self._convert_color(color))

    def draw_ellipse_lines(self, x, y, width, height, color):
        pyray.draw_ellipse_lines(x, y, width, height, self._convert_color(color))

    def draw_ring(self, center_x, center_y, inner_radius, outer_radius,
                        start_angle, end_angle, segments, color):
        pyray.draw_ring(
            pyray.Vector2(center_x, center_y),
            inner_radius,
            outer_radius,
            start_angle,
            end_angle,
            segments,
            self._convert_color(color)
        )

    def draw_ring_lines(self, center_x, center_y, inner_radius,
                        outer_radius, start_angle, end_angle, segments, color):
        pyray.draw_ring_lines(
            pyray.Vector2(center_x, center_y),
            inner_radius,
            outer_radius,
            start_angle,
            end_angle,
            segments,
            self._convert_color(color)
        )

    def draw_rectangle(self, x, y, width, height, color):
        pyray.draw_rectangle(x, y, width, height, self._convert_color(color))

    def draw_rectangle_lines(self, x, y, width, height, color):
        pyray.draw_rectangle_lines(x, y, width, height, self._convert_color(color))

    def draw_rectangle_rounded(self, x, y, width, height, roundness, segments, color):
        pyray.draw_rectangle_rounded(
            pyray.Rectangle(x, y, width, height),
            roundness,
            segments,
            self._convert_color(color)
        )

    def draw_rectangle_rounded_lines(self, x, y, width, height, roundness,
                        segments, line_thickness, color):
        pyray.draw_rectangle_rounded_lines(
            pyray.Rectangle(x, y, width, height),
            roundness,
            segments,
            line_thickness,
            self._convert_color(color)
        )

    def draw_triangle(self, x1, y1, x2, y2, x3, y3, color):
        pyray.draw_triangle(
            pyray.Vector2(x1, y1),
            pyray.Vector2(x2, y2),
            pyray.Vector2(x3, y3),
            self._convert_color(color)
        )

    def draw_triangle_lines(self, x1, y1, x2, y2, x3, y3, color):
        pyray.draw_triangle_lines(
            pyray.Vector2(x1, y1),
            pyray.Vector2(x2, y2),
            pyray.Vector2(x3, y3),
            self._convert_color(color)
        )

    def draw_poly(self, center_x, center_y, sides, radius, rotation, color):
        pyray.draw_poly(
            pyray.Vector2(center_x, center_y),
            sides,
            radius,
            rotation,
            self._convert_color(color)
        )

    def draw_poly_lines(self, center_x, center_y, sides, radius, rotation, color):
        pyray.draw_poly_lines(
            pyray.Vector2(center_x, center_y),
            sides,
            radius,
            rotation,
            self._convert_color(color)
        )

    def draw_text(self, text, x, y, font_size, color):
        pyray.draw_text(text, x, y, font_size, self._convert_color(color))

    def measure_text(self, text, font_size):
        return pyray.measure_text(text, font_size)

    def draw_text_centered(self, text, x, y, font_size, color):
        text_width = self.measure_text(text, font_size)
        pyray.draw_text(text, x - text_width//2, y, font_size, self._convert_color(color))

    def load_texture(self, file_name):

        return pyray.load_texture(file_name)

    def unload_texture(self, texture):
        pyray.unload_texture(texture)

    def draw_texture(self, texture, pos_x, pos_y, color):
        pyray.draw_texture(texture, pos_x, pos_y, self._convert_color(color))

    def draw_texture_ex(self, texture, pos_x, pos_y, rotation, scale, color):
        pyray.draw_texture_ex(
            texture,
            pyray.Vector2(pos_x, pos_y),
            rotation,
            scale,
            self._convert_color(color)
        )

    def draw_texture_rec(self, texture, source_rec, pos_x, pos_y, color):
        pyray.draw_texture_rec(
            texture,
            source_rec,
            pyray.Vector2(pos_x, pos_y),
            self._convert_color(color)
        )

    def load_image(self, file_name):
        return pyray.load_image(file_name)

    def unload_image(self, image):
        pyray.unload_image(image)

    def image_to_texture(self, image):
        return pyray.load_texture_from_image(image)

    def get_texture_width(self, texture):
        return texture.width

    def get_texture_height(self, texture):
        return texture.height
