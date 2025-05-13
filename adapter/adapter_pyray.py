'''Адаптер отображения'''
from abc import ABC, abstractmethod
import pyray

class PREngine(ABC):
    '''Абстрактный адаптер'''
    # ЦВЕТА
    LIGHTGRAY = (200, 200, 200, 255)
    GRAY = (130, 130, 130, 255)
    DARKGRAY = (80, 80, 80, 255)
    YELLOW = (253, 249, 0, 255)
    GOLD = (255, 203, 0, 255)
    ORANGE = (255, 161, 0, 255)
    PINK = (255, 109, 194, 255)
    RED = (230, 41, 55, 255)
    MAROON = (190, 33, 55, 255)
    GREEN = (0, 228, 48, 255)
    LIME = (0, 158, 47, 255)
    DARKGREEN = (0, 117, 44, 255)
    SKYBLUE = (102, 191, 255, 255)
    BLUE = (0, 121, 241, 255)
    DARKBLUE = (0, 82, 172, 255)
    PURPLE = (200, 122, 255, 255)
    VIOLET = (135, 60, 190, 255)
    DARKPURPLE = (112, 31, 126, 255)
    BEIGE = (211, 176, 131, 255)
    BROWN = (127, 106, 79, 255)
    DARKBROWN = (76, 63, 47, 255)
    WHITE = (255, 255, 255, 255)
    BLACK = (0, 0, 0, 255)
    BLANK = (0, 0, 0, 0)
    MAGENTA = (255, 0, 255, 255)
    RAYWHITE = (245, 245, 245, 255)

    # Методы окна
    @abstractmethod
    def init_window(self, width, height, title):
        '''инициализация окна'''

    @abstractmethod
    def window_should_close(self):
        '''Должно окно закрыться; возвращает bool'''

    @abstractmethod
    def close_window(self):
        '''закрыть окно'''

    @abstractmethod
    def is_window_ready(self):
        '''готово ли окно'''

    @abstractmethod
    def is_window_fullscreen(self):
        '''находится ли окно на весь экран'''

    @abstractmethod
    def is_window_hidden(self):
        '''скрыто ли окно'''

    @abstractmethod
    def is_window_minimized(self):
        '''свернуто ли окно'''

    @abstractmethod
    def is_window_maximized(self):
        '''развернуто ли окно'''

    @abstractmethod
    def is_window_focused(self):
        '''находится ли окно в фокусе'''

    @abstractmethod
    def is_window_resized(self):
        '''был ли изменен размер окна в последнем кадре'''

    @abstractmethod
    def set_window_title(self, title):
        '''установить заголовок для окна'''

    @abstractmethod
    def set_window_position(self, x, y):
        '''Установить положение окна на экране'''

    @abstractmethod
    def set_window_size(self, width, height):
        '''установить размеры окна'''

    @abstractmethod
    def get_window_position(self):
        '''Получить положение окна XY на мониторе'''

    @abstractmethod
    def get_window_scale_dpi(self):
        '''Получить коэффициент DPI масштабирования окна'''

    @abstractmethod
    def get_screen_width(self):
        '''Получить текущую ширину экрана'''

    @abstractmethod
    def get_screen_height(self):
        '''Получить текущую высоту экрана'''

    # Методы рисования
    @abstractmethod
    def begin_drawing(self):
        '''Настройка холста, чтобы начать рисовать'''

    @abstractmethod
    def end_drawing(self):
        '''Завершить рисование холста'''

    @abstractmethod
    def clear_background(self, color):
        '''Установить цвет фона (цвет очистки буфера кадра)'''

    # Методы отрисовки
    @abstractmethod
    def draw_pixel(self, x, y, color):
        '''нарисовать пиксель цвета color в координатах (x, y)'''

    @abstractmethod
    def draw_line(self, start_x, start_y, end_x, end_y, color):
        '''нарисовать отрезок цвета color,
        начинающийся в (start_x, start_y) и заканчивающий в (end_x, end_y)
        '''

    @abstractmethod
    def draw_line_thickness(self, start_x, start_y, end_x, end_y, thickness, color):
        '''нарисовать отрезок толщиной thickness цвета color,
        начинающийся в (start_x, start_y) и заканчивающий в (end_x, end_y)
        '''

    @abstractmethod
    def draw_circle(self, x, y, radius, color):
        '''нарисовать круг цвета color, радиуса radius
        с центром в x, y
        '''

    @abstractmethod
    def draw_circle_lines(self, x, y, radius, color):
        '''нарисовать окружность цвета color, радиуса radius
        с центром в x, y
        '''

    @abstractmethod
    def draw_ellipse(self, x, y, width, height, color):
        '''нарисовать элипс цвета color, высотой height,
        шириной width и с центром в x, y
        '''

    @abstractmethod
    def draw_ellipse_lines(self, x, y, width, height, color):
        '''нарисовать элипс из линий цвета color, высотой height,
        шириной width и с центром в x, y
        '''

    @abstractmethod
    def draw_ring(self, center_x, center_y, inner_radius,
                        outer_radius, start_angle, end_angle, segments, color):
        '''нарисовать кольцо с цеторм в (center_x, center_y) цвета color,
        состоящее из segments сегментов, 
        начинающееся под углом start_angle и заканчивающееся под углом end_angle,
        с внутренним радиусом inner_radius и внешним - outer_radius
        '''

    @abstractmethod
    def draw_ring_lines(self, center_x, center_y, inner_radius, outer_radius,
                        start_angle, end_angle, segments, color):
        '''нарисовать кольцо из линий с цеторм в (center_x, center_y) цвета color,
        состоящее из segments сегментов, 
        начинающееся под углом start_angle и заканчивающееся под углом end_angle,
        с внутренним радиусом inner_radius и внешним - outer_radius
        '''

    @abstractmethod
    def draw_rectangle(self, x, y, width, height, color):
        '''нарисовать прямоугольник цвета color с левым верхним углов в (x, y),
        шириной width, высотой height'''

    @abstractmethod
    def draw_rectangle_lines(self, x, y, width, height, color):
        '''нарисовать прямоугольник из линий цвета color с левым верхним углов в (x, y),
        шириной width, высотой height'''

    @abstractmethod
    def draw_rectangle_rounded(self, x, y, width, height, roundness, segments, color):
        '''нарисовать прямоугольник цвета color с левым верхним углов в (x, y),
        шириной width, высотой height со скругленными краями:
        коэффициент скругленности roundness, с segments сегментами'''

    @abstractmethod
    def draw_rectangle_rounded_lines(self, x, y, width, height, roundness,
                        segments, line_thickness, color):
        '''нарисовать прямоугольник со скругленными краями 
        из линий толщиной line_thickness цвета color 
        с левым верхним углов в (x, y), шириной width, высотой height 
        коэффициент скругленности roundness, с segments сегментами'''

    @abstractmethod
    def draw_triangle(self, x1, y1, x2, y2, x3, y3, color):
        '''нарисовать треугольник цвета color с вершинами в точках:
        (x1, y1), (x2, y2), (x3, y3)'''

    @abstractmethod
    def draw_triangle_lines(self, x1, y1, x2, y2, x3, y3, color):
        '''нарисовать треугольник из линий цвета color с вершинами в точках:
        (x1, y1), (x2, y2), (x3, y3)'''

    @abstractmethod
    def draw_poly(self, center_x, center_y, sides, radius, rotation, color):
        '''нарисовать правильный многоугольник цвета color под углом rotation
        с sides сторонами, радиуса описанной окружности radius с центром в (center_x, center_y)
        '''

    @abstractmethod
    def draw_poly_lines(self, center_x, center_y, sides, radius, rotation, color):
        '''нарисовать правильный многоугольник из линий цвета color под углом rotation
        с sides сторонами, радиуса описанной окружности radius с центром в (center_x, center_y)
        '''

    # Методы для работы с текстом
    @abstractmethod
    def draw_text(self, text, x, y, font_size, color):
        '''написать текст text с левым верхним углом в координатах (х, у)
        размера font_size и цвета color
        '''

    @abstractmethod
    def measure_text(self, text, font_size):
        '''получить ширину текста text для шрифта font_size'''

    @abstractmethod
    def draw_text_centered(self, text, x, y, font_size, color):
        '''написать текст text с центром в координатах (х, у)
        размера font_size и цвета color
        '''

    # Методы для текстур и изображений
    @abstractmethod
    def load_texture(self, file_name):
        '''Загрузить текстуру из файла file_name в память'''

    @abstractmethod
    def unload_texture(self, texture):
        '''Выгрузить текстуру texture из памяти'''

    @abstractmethod
    def draw_texture(self, texture, pos_x, pos_y, color):
        '''нарисовать текстуру texture цвета color
        с верхним левым углом в (pos_x, pos_y)
        '''

    @abstractmethod
    def draw_texture_ex(self, texture, pos_x, pos_y, rotation, scale, color):
        '''нарисовать текстуру texture цвета color
        с верхним левым углом в (pos_x, pos_y) под углом rotation
        в соотношении с реальной картиной scale
        '''

    @abstractmethod
    def draw_texture_rec(self, texture, source_rec, pos_x, pos_y, color):
        '''Нариовать часть текстуры texture, обозначенную прямоугольником'''

    @abstractmethod
    def load_image(self, file_name):
        '''Загрузить изображение из файла file_name в память'''

    @abstractmethod
    def unload_image(self, image):
        '''Выгрузить изображение image из памяти'''

    @abstractmethod
    def image_to_texture(self, image):
        '''Загрузить текстуру из данного изображения image'''

    @abstractmethod
    def get_texture_width(self, texture):
        '''Получить ширину текстуры'''

    @abstractmethod
    def get_texture_height(self, texture):
        '''Получить высоту текстуры'''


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

def main():
    '''Пример использования'''
    pr = PyRayAdapter()

    pr.init_window(800, 450, "PyRay Adapter test")

    texture = pr.load_texture('image.png')

    while not pr.window_should_close():
        pr.begin_drawing()
        pr.clear_background(pr.WHITE)

        pr.draw_text("Example", 20, 20, 20, pr.BLACK)
        pr.draw_circle(100, 100, 30, pr.RED)
        pr.draw_rectangle(200, 80, 100, 40, pr.BLUE)
        pr.draw_line(300, 120, 400, 80, pr.GREEN)
        pr.draw_triangle(500, 80, 570, 130, 430, 130, pr.PURPLE)

        if texture.id > 0:
            pr.draw_texture(texture, 200, 200, pr.WHITE)

        pr.end_drawing()

    pr.unload_texture(texture)
    pr.close_window()

if __name__ == "__main__":
    main()
