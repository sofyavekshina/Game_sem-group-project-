'''Абстрактный адаптер'''
from abc import ABC, abstractmethod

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
