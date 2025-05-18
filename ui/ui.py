# from ui.abstract_ui import Pyray_UI, UIParams, RenderType
# import pyray
# import math
# import random
# from typing import Dict, Any, Callable, Optional, Tuple, List
# from baselogic.render import PyrayRenderRect


# class Particle:
#     """Класс для создания эффекта частиц при взаимодействии с UI элементами"""

#     def __init__(self, x: float, y: float, color: Tuple[int, int, int, int],
#                 velocity: Tuple[float, float], lifetime: float = 1.0,
#                 size: float = 2.0, gravity: float = 0.0):
#         self.x = x
#         self.y = y
#         self.base_color = color
#         self.color = color
#         self.velocity = velocity
#         self.lifetime = lifetime
#         self.max_lifetime = lifetime
#         self.size = size
#         self.gravity = gravity

#     def update(self, delta_time: float) -> bool:
#         """
#         Обновляет состояние частицы

#         :param delta_time: Время, прошедшее с последнего кадра
#         :return: True, если частица ещё жива, False если её жизненный цикл завершен
#         """
#         self.x += self.velocity[0] * delta_time
#         self.y += self.velocity[1] * delta_time

#         # Применяем гравитацию к вертикальной скорости
#         if self.gravity != 0:
#             self.velocity = (
#                 self.velocity[0],
#                 self.velocity[1] + self.gravity * delta_time
#             )

#         # Уменьшаем время жизни
#         self.lifetime -= delta_time

#         # Уменьшаем прозрачность по мере уменьшения времени жизни
#         alpha_factor = self.lifetime / self.max_lifetime
#         r, g, b, a = self.base_color
#         self.color = (r, g, b, int(a * alpha_factor))

#         return self.lifetime > 0

#     def draw(self) -> None:
#         """Отрисовывает частицу"""
#         pyray.draw_circle(int(self.x), int(self.y), self.size, self.color)


# class ParticleSystem:
#     """Система управления частицами для UI эффектов"""

#     def __init__(self):
#         self.particles: List[Particle] = []

#     def add_particle(self, particle: Particle) -> None:
#         """Добавляет частицу в систему"""
#         self.particles.append(particle)

#     def create_particles_burst(self, x: float, y: float, color: Tuple[int, int, int, int],
#                             count: int = 10, speed_min: float = 50.0, speed_max: float = 150.0,
#                             lifetime_min: float = 0.3, lifetime_max: float = 1.0,
#                             size_min: float = 1.0, size_max: float = 3.0,
#                             gravity: float = 0.0,
#                             direction: Optional[Tuple[float, float]] = None,
#                             direction_variance: float = 0.0) -> None:
#         """
#         Создаёт группу частиц, разлетающихся во всех направлениях из одной точки
#         или в определенном направлении, если оно указано

#         :param x: Координата X центра взрыва
#         :param y: Координата Y центра взрыва
#         :param color: Цвет частиц
#         :param count: Количество создаваемых частиц
#         :param speed_min: Минимальная скорость частиц
#         :param speed_max: Максимальная скорость частиц
#         :param lifetime_min: Минимальное время жизни частицы
#         :param lifetime_max: Максимальное время жизни частицы
#         :param size_min: Минимальный размер частицы
#         :param size_max: Максимальный размер частицы
#         :param gravity: Сила гравитации, применяемая к частицам
#         :param direction: Кортеж (dx, dy), указывающий направление движения частиц
#                         Если None, частицы разлетаются во всех направлениях
#         :param direction_variance: Отклонение от указанного направления (0.0 - 1.0)
#         """
#         for _ in range(count):
#             # Определяем скорость и направление
#             speed = random.uniform(speed_min, speed_max)

#             if direction is None:
#                 # Случайное направление в радианах (0 - 2π)
#                 angle = random.uniform(0, 2 * math.pi)
#                 vel_x = math.cos(angle) * speed
#                 vel_y = math.sin(angle) * speed
#             else:
#                 # Берем указанное направление и добавляем отклонение если нужно
#                 dx, dy = direction
#                 # Нормализуем вектор направления
#                 direction_length = math.sqrt(dx*dx + dy*dy)
#                 if direction_length > 0:
#                     dx = dx / direction_length
#                     dy = dy / direction_length

#                     if direction_variance > 0:
#                         # Применяем случайное отклонение
#                         angle_variance = random.uniform(-direction_variance, direction_variance) * math.pi
#                         # Поворачиваем вектор направления
#                         cos_var = math.cos(angle_variance)
#                         sin_var = math.sin(angle_variance)
#                         dx_new = dx * cos_var - dy * sin_var
#                         dy_new = dx * sin_var + dy * cos_var
#                         dx, dy = dx_new, dy_new

#                 vel_x = dx * speed
#                 vel_y = dy * speed

#             # Случайное время жизни и размер
#             lifetime = random.uniform(lifetime_min, lifetime_max)
#             size = random.uniform(size_min, size_max)

#             # Создаем частицу и добавляем в систему
#             particle = Particle(
#                 x, y, color, (vel_x, vel_y), lifetime, size, gravity
#             )
#             self.add_particle(particle)

#     def create_directional_burst(self, x: float, y: float, color: Tuple[int, int, int, int],
#                             direction: float, spread: float = math.pi/4,
#                             count: int = 10, speed_min: float = 50.0, speed_max: float = 150.0,
#                             lifetime_min: float = 0.3, lifetime_max: float = 1.0,
#                             size_min: float = 1.0, size_max: float = 3.0,
#                             gravity: float = 0.0) -> None:
#         """
#         Создаёт группу частиц, разлетающихся в заданном направлении с разбросом

#         :param x: Координата X центра взрыва
#         :param y: Координата Y центра взрыва
#         :param color: Цвет частиц
#         :param direction: Базовое направление в радианах (0 = вправо, pi/2 = вниз)
#         :param spread: Максимальный разброс от базового направления в радианах
#         :param count: Количество создаваемых частиц
#         :param speed_min: Минимальная скорость частиц
#         :param speed_max: Максимальная скорость частиц
#         :param lifetime_min: Минимальное время жизни частицы
#         :param lifetime_max: Максимальное время жизни частицы
#         :param size_min: Минимальный размер частицы
#         :param size_max: Максимальный размер частицы
#         :param gravity: Сила гравитации, применяемая к частицам
#         """
#         for _ in range(count):
#             # Случайное направление в пределах разброса
#             angle = direction + random.uniform(-spread, spread)
#             # Случайная скорость
#             speed = random.uniform(speed_min, speed_max)
#             # Компоненты скорости по X и Y
#             vel_x = math.cos(angle) * speed
#             vel_y = math.sin(angle) * speed

#             # Случайное время жизни и размер
#             lifetime = random.uniform(lifetime_min, lifetime_max)
#             size = random.uniform(size_min, size_max)

#             # Случайное отклонение от центральной точки
#             offset_x = random.uniform(-5, 5)
#             offset_y = random.uniform(-5, 5)

#             # Создаем частицу и добавляем в систему
#             particle = Particle(
#                 x + offset_x, y + offset_y, color, (vel_x, vel_y), lifetime, size, gravity
#             )
#             self.add_particle(particle)

#     def update(self, delta_time: float) -> None:
#         """
#         Обновляет состояние всех частиц в системе

#         :param delta_time: Время, прошедшее с последнего кадра
#         """
#         # Используем копию списка, чтобы можно было безопасно удалять элементы
#         for i in range(len(self.particles) - 1, -1, -1):
#             if not self.particles[i].update(delta_time):
#                 # Если частица мертва, удаляем её
#                 self.particles.pop(i)

#     def draw(self) -> None:
#         """Отрисовывает все частицы в системе"""
#         for particle in self.particles:
#             particle.draw()

#     def clear(self) -> None:
#         """Очищает все частицы из системы"""
#         self.particles.clear()


# # Создаём глобальную систему частиц для использования во всех UI элементах
# particle_system = ParticleSystem()

# class Text(Pyray_UI):
#     """
#     Class for displaying text using Pyray.
#     """

#     def __init__(self, params: UIParams, text: str, font_size: int, color: Tuple[int, int, int, int], custom_font=None):
#         super().__init__(params)
#         self.text = text
#         self.font_size = font_size
#         self.color = color
#         self.custom_font = custom_font

#     def draw(self, *args: Any, **kwargs: Any) -> None:
#         if self.custom_font:
#             # Используем пользовательский шрифт
#             spacing = 1.0  # Стандартное расстояние между символами
#             pyray.draw_text_ex(
#                 self.custom_font,
#                 self.text,
#                 pyray.Vector2(int(self.params.x), int(self.params.y)),
#                 self.font_size,
#                 spacing,
#                 self.color
#             )
#         else:
#             # Используем стандартный шрифт, если пользовательский не доступен
#             pyray.draw_text(self.text, int(self.params.x), int(self.params.y), self.font_size, self.color)


# class Block(Pyray_UI):
#     """
#     Class for displaying a block (rectangle) using Pyray.
#     """

#     def __init__(self, params: UIParams, color: Tuple[int, int, int, int]):
#         super().__init__(params)
#         self.color = color

#     def draw(self, *args: Any, **kwargs: Any) -> None:
#         self._draw_rect({'color': self.color})


# class Slider(Pyray_UI):
#     """
#     Class for displaying a settings slider using Pyray.
#     Features smooth animations for hover and interaction.
#     """

#     def __init__(self, params: UIParams, label: str, min_value: float, max_value: float,
#                 current_value: float, font_size: int, color: Tuple[int, int, int, int],
#                 on_change_callback: Optional[Callable[[float], None]] = None, custom_font=None):
#         super().__init__(params)
#         self.label = label
#         self.min_value = min_value
#         self.max_value = max_value
#         self.current_value = current_value
#         self.font_size = font_size
#         self.color = color
#         self.on_change_callback = on_change_callback
#         self.is_dragging = False
#         self.custom_font = custom_font

#         # Calculate dimensions for slider components
#         if custom_font:
#             # Для пользовательского шрифта используем другой метод измерения текста
#             text_size = pyray.measure_text_ex(custom_font, label, font_size, 1.0)
#             self.label_width = text_size.x
#         else:
#             self.label_width = pyray.measure_text(label, font_size)

#         self.slider_x = params.x + self.label_width + 20  # Offset from label
#         self.slider_width = params.width - self.label_width - 30  # Remaining width minus padding
#         self.slider_height = 8
#         self.slider_y = params.y + (params.height - self.slider_height) / 2

#         # Calculate knob position and dimensions
#         self.base_knob_radius = 10  # Исходный радиус кнопки
#         self.knob_radius = self.base_knob_radius
#         self.knob_x = self._value_to_position(current_value)
#         self.knob_y = self.slider_y + self.slider_height / 2

#         # Hover effect for knob
#         self.is_hovered = False
#         self.hover_alpha = 0.0
#         self.hover_speed = 8.0
#         self.base_knob_color = color
#         self.hover_knob_color = self._brighten_color(color, 70)
#         self.knob_color = color

#         # Эффекты пульсации и анимации
#         self.pulse_time = 0.0
#         self.pulse_speed = 3.0
#         self.pulse_amount = 0.15  # Насколько сильно пульсирует кнопка

#         # Анимация полосы заполнения
#         self.visual_fill_width = 0  # Визуальная ширина заполнения для анимации
#         self.fill_animation_speed = 10.0

#         # Анимация нажатия
#         self.is_clicked = False
#         self.click_scale = 1.0
#         self.click_scale_speed = 15.0

#         # Анимированные эффекты для слайдера
#         self.track_color = (80, 80, 80, 255)  # Цвет фона слайдера
#         self.track_hover_color = (100, 100, 100, 255)  # Цвет при наведении
#         self.current_track_color = self.track_color

#         # Анимация текста значения
#         self.value_text_alpha = 0.0  # Прозрачность текста значения
#         self.value_text_alpha_speed = 5.0
#         self.last_value = current_value
#         self.display_value = current_value  # Плавно анимируемое значение для отображения

#     def _brighten_color(self, color: Tuple[int, int, int, int], amount: int = 50) -> Tuple[int, int, int, int]:
#         """Brighten a color for hover effect while preserving alpha"""
#         r, g, b, a = color
#         r = min(r + amount, 255)
#         g = min(g + amount, 255)
#         b = min(b + amount, 255)
#         return (r, g, b, a)

#     def _lerp_color(self, color1: Tuple[int, int, int, int],
#                     color2: Tuple[int, int, int, int],
#                     t: float) -> Tuple[int, int, int, int]:
#         """Linear interpolation between two colors"""
#         r1, g1, b1, a1 = color1
#         r2, g2, b2, a2 = color2
#         r = int(r1 + (r2 - r1) * t)
#         g = int(g1 + (g2 - g1) * t)
#         b = int(b1 + (b2 - b1) * t)
#         a = int(a1 + (a2 - a1) * t)
#         return (r, g, b, a)

#     def _lerp(self, a: float, b: float, t: float) -> float:
#         """Линейная интерполяция между двумя значениями"""
#         return a + (b - a) * t

#     def _value_to_position(self, value: float) -> float:
#         """Convert slider value to x position"""
#         value_range = self.max_value - self.min_value
#         position_range = self.slider_width
#         normalized_value = (value - self.min_value) / value_range if value_range > 0 else 0
#         return self.slider_x + normalized_value * position_range

#     def _position_to_value(self, position: float) -> float:
#         """Convert x position to slider value"""
#         position_range = self.slider_width
#         value_range = self.max_value - self.min_value
#         normalized_position = (position - self.slider_x) / position_range if position_range > 0 else 0
#         normalized_position = max(0.0, min(1.0, normalized_position))  # Clamp to valid range
#         return self.min_value + normalized_position * value_range

#     def update(self, delta_time: float) -> None:
#         """Update slider state, handle dragging and hovering"""
#         mouse_pos = pyray.get_mouse_position()
#         mouse_x, mouse_y = mouse_pos.x, mouse_pos.y

#         # Проверяем наведение на слайдер и на ручку
#         track_hovered = (
#             self.slider_x <= mouse_x <= self.slider_x + self.slider_width and
#             self.slider_y - 10 <= mouse_y <= self.slider_y + self.slider_height + 10
#         )

#         # Проверяем наведение на ручку слайдера
#         dx = mouse_x - self.knob_x
#         dy = mouse_y - self.knob_y
#         distance_squared = dx * dx + dy * dy
#         was_hovered = self.is_hovered
#         knob_hovered = distance_squared <= ((self.knob_radius + 5) * (self.knob_radius + 5))

#         self.is_hovered = knob_hovered or (track_hovered and not knob_hovered)

#         # Проверка нажатия кнопки
#         if pyray.is_mouse_button_pressed(pyray.MOUSE_BUTTON_LEFT) and knob_hovered:
#             self.is_clicked = True
#             self.click_scale = 0.8  # При нажатии ручка уменьшается
#         elif pyray.is_mouse_button_released(pyray.MOUSE_BUTTON_LEFT):
#             self.is_clicked = False

#         # Обновляем масштаб нажатия
#         target_scale = 0.8 if self.is_clicked else 1.0
#         self.click_scale += (target_scale - self.click_scale) * self.click_scale_speed * delta_time

#         # Handle dragging
#         if pyray.is_mouse_button_down(pyray.MOUSE_BUTTON_LEFT):
#             if self.is_dragging or knob_hovered:
#                 self.is_dragging = True
#                 new_x = max(self.slider_x, min(self.slider_x + self.slider_width, mouse_x))
#                 self.knob_x = new_x
#                 new_value = self._position_to_value(new_x)

#                 if new_value != self.current_value:
#                     self.last_value = self.current_value
#                     self.current_value = new_value
#                     self.value_text_alpha = 1.0  # Показываем текст значения при изменении

#                     # Создаем эффект частиц при перетаскивании ручки слайдера
#                     # Частицы следуют за движением ручки слайдера
#                     particle_system.create_particles_burst(
#                         self.knob_x, self.knob_y,
#                         (220, 220, 220, 150),  # Полупрозрачный белый
#                         count=3,  # Немного частиц для плавного эффекта
#                         speed_min=30.0,
#                         speed_max=60.0,
#                         lifetime_min=0.1,
#                         lifetime_max=0.3,
#                         size_min=0.8,
#                         size_max=1.5
#                     )

#                     if self.on_change_callback:
#                         self.on_change_callback(new_value)
#         else:
#             self.is_dragging = False

#         # Анимируем отображаемое значение
#         self.display_value = self._lerp(self.display_value, self.current_value, delta_time * 8.0)

#         # Анимируем визуальную ширину заполнения для плавности
#         target_fill_width = self.knob_x - self.slider_x
#         self.visual_fill_width += (target_fill_width - self.visual_fill_width) * self.fill_animation_speed * delta_time

#         # Update hover effect
#         target_alpha = 1.0 if self.is_hovered or self.is_dragging else 0.0
#         self.hover_alpha += (target_alpha - self.hover_alpha) * self.hover_speed * delta_time
#         self.hover_alpha = max(0.0, min(1.0, self.hover_alpha))

#         # Обновляем цвет дорожки в зависимости от наведения
#         self.current_track_color = self._lerp_color(
#             self.track_color,
#             self.track_hover_color,
#             self.hover_alpha
#         )

#         # Обновляем пульсацию, только если наведены на ручку
#         if knob_hovered or self.is_dragging:
#             self.pulse_time += delta_time * self.pulse_speed
#             if self.pulse_time > 2 * math.pi:  # Полный цикл
#                 self.pulse_time -= 2 * math.pi

#         # Анимация прозрачности значения - постепенно исчезает
#         if not self.is_dragging:
#             self.value_text_alpha = max(0.0, self.value_text_alpha - delta_time * self.value_text_alpha_speed)

#         # Обновляем параметры для анимации радиуса ручки
#         pulse_factor = 0
#         if knob_hovered or self.is_dragging:
#             pulse_factor = self.pulse_amount * (math.sin(self.pulse_time) + 1) / 2

#         # Применяем масштабирование к размеру ручки
#         scale_factor = self.click_scale * (1.0 + pulse_factor)
#         self.knob_radius = self.base_knob_radius * scale_factor

#         # Update colors with smoother transition
#         self.knob_color = self._lerp_color(self.base_knob_color, self.hover_knob_color, self.hover_alpha)

#     def draw(self, *args: Any, **kwargs: Any) -> None:
#         # Draw label
#         if self.custom_font:
#             # Используем пользовательский шрифт для лейбла
#             spacing = 1.0
#             pyray.draw_text_ex(
#                 self.custom_font,
#                 self.label,
#                 pyray.Vector2(
#                     int(self.params.x),
#                     int(self.params.y + (self.params.height - self.font_size) / 2)
#                 ),
#                 self.font_size,
#                 spacing,
#                 self.color
#             )
#         else:
#             # Используем стандартный шрифт, если пользовательский не доступен
#             pyray.draw_text(
#                 self.label,
#                 int(self.params.x),
#                 int(self.params.y + (self.params.height - self.font_size) / 2),
#                 self.font_size,
#                 self.color
#             )

#         # Draw slider track with rounded corners (background)
#         pyray.draw_rectangle_rounded(
#             pyray.Rectangle(
#                 int(self.slider_x),
#                 int(self.slider_y),
#                 int(self.slider_width),
#                 int(self.slider_height)
#             ),
#             0.5,  # Радиус закругления (половина высоты)
#             10,  # Количество сегментов для закругления
#             self.current_track_color
#         )

#         # Draw filled portion of slider with rounded corners
#         if self.visual_fill_width > 0:
#             pyray.draw_rectangle_rounded(
#                 pyray.Rectangle(
#                     int(self.slider_x),
#                     int(self.slider_y),
#                     int(self.visual_fill_width),
#                     int(self.slider_height)
#                 ),
#                 0.5,  # Радиус закругления (половина высоты)
#                 10,  # Количество сегментов для закругления
#                 self.color
#             )

#         # Draw knob
#         pyray.draw_circle(
#             int(self.knob_x),
#             int(self.knob_y),
#             self.knob_radius,
#             self.knob_color
#         )

#         # Draw value text with fading effect
#         if self.value_text_alpha > 0.01:
#             value_text = f"{int(self.display_value * 100)}%"

#             # Создаем цвет с анимированной прозрачностью
#             r, g, b, a = self.color
#             text_color = (r, g, b, int(a * self.value_text_alpha))

#             if self.custom_font:
#                 # Используем пользовательский шрифт для текста значения
#                 spacing = 1.0
#                 text_size = pyray.measure_text_ex(self.custom_font, value_text, self.font_size, spacing)
#                 value_text_width = text_size.x

#                 pyray.draw_text_ex(
#                     self.custom_font,
#                     value_text,
#                     pyray.Vector2(
#                         int(self.slider_x + self.slider_width + 10),
#                         int(self.params.y + (self.params.height - self.font_size) / 2)
#                     ),
#                     self.font_size,
#                     spacing,
#                     text_color
#                 )
#             else:
#                 # Используем стандартный шрифт, если пользовательский не доступен
#                 value_text_width = pyray.measure_text(value_text, self.font_size)

#                 pyray.draw_text(
#                     value_text,
#                     int(self.slider_x + self.slider_width + 10),
#                     int(self.params.y + (self.params.height - self.font_size) / 2),
#                     self.font_size,
#                     text_color
#                 )

#     def handle_click(self, mouse_pos: tuple) -> bool:
#         """
#         Handle click on slider - jumps to clicked position and creates particle effects
#         """
#         mouse_x, mouse_y = mouse_pos

#         # Проверяем, что клик был на дорожке слайдера
#         track_clicked = (
#             self.slider_x <= mouse_x <= self.slider_x + self.slider_width and
#             self.slider_y - 10 <= mouse_y <= self.slider_y + self.slider_height + 10
#         )

#         # Проверяем, что клик был на ручке слайдера
#         dx = mouse_x - self.knob_x
#         dy = mouse_y - self.knob_y
#         distance_squared = dx * dx + dy * dy
#         knob_clicked = distance_squared <= (self.knob_radius * self.knob_radius)

#         if track_clicked or knob_clicked:
#             # Создаем эффект частиц при клике на слайдер
#             # Определяем точку создания частиц
#             particle_x = self.knob_x if knob_clicked else mouse_x
#             particle_y = self.knob_y if knob_clicked else self.slider_y

#             # Создаем улучшенные эффекты частиц
#             primary_color = (220, 220, 255, 200)  # Основной цвет с голубоватым оттенком
#             secondary_color = (255, 255, 255, 180)  # Яркий белый цвет

#             # Основные частицы в точке клика - увеличиваем количество и время жизни
#             particle_system.create_particles_burst(
#                 particle_x, particle_y,
#                 primary_color,
#                 count=15,  # Увеличиваем количество частиц
#                 speed_min=40.0,  # Немного снижаем минимальную скорость для большей плавности
#                 speed_max=130.0,
#                 lifetime_min=0.3,  # Увеличиваем время жизни
#                 lifetime_max=0.8,
#                 size_min=1.0,
#                 size_max=2.5  # Увеличиваем максимальный размер
#             )

#             # Добавляем эффект свечения в точке клика
#             particle_system.create_particles_burst(
#                 particle_x, particle_y,
#                 secondary_color,
#                 count=6,
#                 speed_min=10.0,  # Медленные частицы для эффекта свечения
#                 speed_max=30.0,
#                 lifetime_min=0.5,
#                 lifetime_max=1.2,
#                 size_min=1.5,
#                 size_max=3.0
#             )

#             # Если был клик на ручку, добавляем улучшенные горизонтальные эффекты
#             if knob_clicked:
#                 # Направление вправо по линии слайдера
#                 particle_system.create_directional_burst(
#                     particle_x, particle_y,
#                     (240, 240, 255, 180),
#                     direction=0,  # Вправо
#                     spread=math.pi/5,  # Более узкий спред по горизонтали
#                     count=7,  # Больше частиц
#                     speed_min=80.0,
#                     speed_max=160.0,
#                     lifetime_min=0.3,
#                     lifetime_max=0.6,
#                     size_min=1.0,
#                     size_max=2.0
#                 )

#                 particle_system.create_directional_burst(
#                     particle_x, particle_y,
#                     (240, 240, 240, 180),
#                     direction=math.pi,  # Влево
#                     spread=math.pi/4,
#                     count=5,
#                     speed_min=80.0,
#                     speed_max=150.0,
#                     lifetime_min=0.3,
#                     lifetime_max=0.6,
#                     size_min=1.0,
#                     size_max=2.0
#                 )

#             # Если клик на дорожке, но не на ручке - перемещаем ручку к позиции клика
#             if track_clicked and not knob_clicked:
#                 self.knob_x = max(self.slider_x, min(self.slider_x + self.slider_width, mouse_x))
#                 new_value = self._position_to_value(self.knob_x)

#                 if new_value != self.current_value:
#                     self.last_value = self.current_value
#                     self.current_value = new_value
#                     self.value_text_alpha = 1.0  # Показываем текст значения при изменении
#                     if self.on_change_callback:
#                         self.on_change_callback(new_value)

#             return True
#         return False


# class Button(Pyray_UI):
#     """
#     Class for displaying a button with outline (no background) and text using Pyray.
#     Includes advanced hover animation effects including scaling, pulsation and color transitions.
#     """

#     def __init__(self, params: UIParams, text: str, font_size: int, text_color: Tuple[int, int, int, int],
#                 stroke_color: Tuple[int, int, int, int], stroke_thickness: int = 2,
#                 on_click_callback: Optional[Callable] = None, custom_font=None):
#         super().__init__(params)
#         self.text = text
#         self.font_size = font_size
#         self.base_text_color = text_color
#         self.text_color = text_color
#         self.base_stroke_color = stroke_color
#         self.stroke_color = stroke_color
#         self.base_stroke_thickness = stroke_thickness
#         self.stroke_thickness = stroke_thickness
#         self.on_click_callback = on_click_callback
#         self.is_hovered = False
#         self.is_clicked = False
#         self.hover_alpha = 0.0  # For smooth transition
#         self.hover_speed = 8.0  # Animation speed factor
#         self.custom_font = custom_font

#         # Размеры и положение кнопки
#         self.original_width = params.width
#         self.original_height = params.height
#         self.original_x = params.x
#         self.original_y = params.y

#         # Анимация пульсации
#         self.pulse_time = 0.0
#         self.pulse_speed = 3.0
#         self.pulse_amount = 0.05  # Насколько сильно пульсирует кнопка

#         # Анимация нажатия
#         self.click_scale = 1.0
#         self.click_scale_speed = 15.0

#         # Hover color effects - making colors brighter
#         self.hover_text_color = self._brighten_color(text_color, 70)
#         self.hover_stroke_color = self._brighten_color(stroke_color, 70)

#         # Calculate text position to center text within button
#         if custom_font:
#             # Для пользовательского шрифта используем другой метод измерения текста
#             text_size = pyray.measure_text_ex(custom_font, text, font_size, 1.0)
#             self.text_width = text_size.x
#         else:
#             self.text_width = pyray.measure_text(text, font_size)

#         self.text_x = params.x + (params.width - self.text_width) / 2
#         self.text_y = params.y + (params.height - font_size) / 2

#     def _brighten_color(self, color: Tuple[int, int, int, int], amount: int = 50) -> Tuple[int, int, int, int]:
#         """Brighten a color for hover effect while preserving alpha"""
#         r, g, b, a = color
#         # Make color brighter, but cap at 255
#         r = min(r + amount, 255)
#         g = min(g + amount, 255)
#         b = min(b + amount, 255)
#         return (r, g, b, a)

#     def _lerp_color(self, color1: Tuple[int, int, int, int],
#                     color2: Tuple[int, int, int, int],
#                     t: float) -> Tuple[int, int, int, int]:
#         """Linear interpolation between two colors"""
#         r1, g1, b1, a1 = color1
#         r2, g2, b2, a2 = color2
#         r = int(r1 + (r2 - r1) * t)
#         g = int(g1 + (g2 - g1) * t)
#         b = int(b1 + (b2 - b1) * t)
#         a = int(a1 + (a2 - a1) * t)
#         return (r, g, b, a)

#     def _lerp(self, a: float, b: float, t: float) -> float:
#         """Линейная интерполяция между двумя значениями"""
#         return a + (b - a) * t

#     def update(self, delta_time: float) -> None:
#         """
#         Update button state including hover animations and scaling effects

#         :param delta_time: Time since last frame in seconds
#         """
#         mouse_pos = pyray.get_mouse_position()
#         was_hovered = self.is_hovered

#         # Проверяем наведение по исходным координатам кнопки, а не по анимированным
#         x, y = mouse_pos.x, mouse_pos.y
#         self.is_hovered = (self.original_x <= x <= self.original_x + self.original_width and
#                             self.original_y <= y <= self.original_y + self.original_height)

#         # Проверка нажатия кнопки
#         if pyray.is_mouse_button_pressed(pyray.MOUSE_BUTTON_LEFT) and self.is_hovered:
#             self.is_clicked = True
#             self.click_scale = 0.95  # При нажатии кнопка немного уменьшается
#         elif pyray.is_mouse_button_released(pyray.MOUSE_BUTTON_LEFT):
#             self.is_clicked = False

#         # Обновляем масштаб нажатия
#         target_scale = 0.95 if self.is_clicked else 1.0
#         self.click_scale += (target_scale - self.click_scale) * self.click_scale_speed * delta_time

#         # Update hover state with smooth transition
#         target_alpha = 1.0 if self.is_hovered else 0.0
#         self.hover_alpha += (target_alpha - self.hover_alpha) * self.hover_speed * delta_time
#         self.hover_alpha = max(0.0, min(1.0, self.hover_alpha))  # Clamp between 0 and 1

#         # Обновляем пульсацию, только если наведены на кнопку
#         if self.is_hovered:
#             self.pulse_time += delta_time * self.pulse_speed
#             if self.pulse_time > 2 * 3.14159:  # Полный цикл
#                 self.pulse_time -= 2 * 3.14159

#         # Интерполируем толщину линий для более заметного эффекта наведения
#         target_thickness = self.base_stroke_thickness * 1.5 if self.is_hovered else self.base_stroke_thickness
#         self.stroke_thickness = self._lerp(self.stroke_thickness, target_thickness, delta_time * 8.0)

#         # Interpolate colors for smooth transition
#         self.text_color = self._lerp_color(self.base_text_color, self.hover_text_color, self.hover_alpha)
#         self.stroke_color = self._lerp_color(self.base_stroke_color, self.hover_stroke_color, self.hover_alpha)

#         # Обновляем параметры для анимации масштабирования
#         pulse_factor = 0
#         if self.is_hovered:
#             pulse_factor = self.pulse_amount * (math.sin(self.pulse_time) + 1) / 2

#         # Применяем масштабирование к размерам кнопки
#         scale_factor = self.click_scale * (1.0 + pulse_factor)
#         scaled_width = self.original_width * scale_factor
#         scaled_height = self.original_height * scale_factor

#         # Обновляем положение так, чтобы кнопка масштабировалась от центра
#         x_offset = (scaled_width - self.original_width) / 2
#         y_offset = (scaled_height - self.original_height) / 2

#         # Обновляем параметры
#         self.params.width = scaled_width
#         self.params.height = scaled_height
#         self.params.x = self.original_x - x_offset
#         self.params.y = self.original_y - y_offset

#         # Обновляем позицию текста
#         self.text_x = self.params.x + (self.params.width - self.text_width) / 2
#         self.text_y = self.params.y + (self.params.height - self.font_size) / 2

#     def draw(self, *args: Any, **kwargs: Any) -> None:
#         # Draw the stroke (outline) of the button
#         pyray.draw_rectangle_lines_ex(
#             pyray.Rectangle(
#                 int(self.params.x),
#                 int(self.params.y),
#                 int(self.params.width),
#                 int(self.params.height)
#             ),
#             int(self.stroke_thickness),
#             self.stroke_color
#         )

#         # Draw the text centered within the button
#         if self.custom_font:
#             # Используем пользовательский шрифт
#             spacing = 1.0  # Стандартное расстояние между символами
#             pyray.draw_text_ex(
#                 self.custom_font,
#                 self.text,
#                 pyray.Vector2(int(self.text_x), int(self.text_y)),
#                 self.font_size,
#                 spacing,
#                 self.text_color
#             )
#         else:
#             # Используем стандартный шрифт, если пользовательский не доступен
#             pyray.draw_text(
#                 self.text,
#                 int(self.text_x),
#                 int(self.text_y),
#                 self.font_size,
#                 self.text_color
#             )

#     def handle_click(self, mouse_pos: tuple) -> bool:
#         """
#         Handles clicks on the button and executes callback if provided.
#         Creates particle effects on click.

#         :param mouse_pos: Current mouse position as (x, y)
#         :return: True if button was clicked, False otherwise
#         """
#         # Проверяем клик по исходным координатам кнопки, а не по анимированным
#         x, y = mouse_pos
#         is_clicked = (self.original_x <= x <= self.original_x + self.original_width and
#                     self.original_y <= y <= self.original_y + self.original_height)

#         if is_clicked and self.on_click_callback:
#             # Создаем эффект частиц при клике на кнопку
#             button_center_x = self.params.x + self.params.width / 2
#             button_center_y = self.params.y + self.params.height / 2

#             # Создаем разноцветные эффекты частиц для большей выразительности

#             # Базовый цвет частиц с голубоватым оттенком - на основе цвета обводки
#             primary_color = self._brighten_color(self.stroke_color, 60)
#             # Яркий акцентный цвет для выделения - на основе цвета текста
#             accent_color = self._brighten_color(self.text_color, 80)

#             # Основные частицы во все стороны от центра кнопки - увеличиваем количество
#             particle_system.create_particles_burst(
#                 button_center_x, button_center_y,
#                 primary_color,
#                 count=20,  # Значительно увеличиваем количество частиц
#                 speed_min=70.0,  # Немного снижаем минимальную скорость для плавности
#                 speed_max=220.0,  # Увеличиваем максимальную скорость
#                 lifetime_min=0.4,  # Увеличиваем время жизни частиц
#                 lifetime_max=1.0,
#                 size_min=1.0,
#                 size_max=2.8  # Увеличиваем максимальный размер частиц
#             )

#             # Добавляем яркое свечение вокруг места клика
#             particle_system.create_particles_burst(
#                 button_center_x, button_center_y,
#                 accent_color,
#                 count=8,
#                 speed_min=15.0,  # Медленные частицы для эффекта свечения
#                 speed_max=40.0,
#                 lifetime_min=0.6,
#                 lifetime_max=1.2,
#                 size_min=2.0,
#                 size_max=3.5
#             )

#             # Эффектные направленные частицы, вылетающие вверх с эффектом конфетти
#             particle_system.create_directional_burst(
#                 button_center_x, button_center_y,
#                 accent_color,
#                 direction=-math.pi/2,  # Вверх
#                 spread=math.pi/2.5,    # Более узкий разброс для концентрации эффекта
#                 count=15,  # Увеличиваем количество частиц
#                 speed_min=120.0,
#                 speed_max=280.0,  # Увеличиваем скорость для более динамичного эффекта
#                 lifetime_min=0.5,
#                 lifetime_max=1.2,
#                 size_min=1.8,
#                 size_max=3.2,
#                 gravity=180.0  # Увеличиваем гравитацию для более выразительного эффекта падения
#             )

#             # Добавляем дополнительный горизонтальный веер частиц
#             particle_system.create_directional_burst(
#                 button_center_x, button_center_y,
#                 (255, 255, 255, 200),  # Яркие белые частицы
#                 direction=0,  # Вправо
#                 spread=math.pi/1.5,  # Широкий разброс для веера
#                 count=12,
#                 speed_min=80.0,
#                 speed_max=180.0,
#                 lifetime_min=0.3,
#                 lifetime_max=0.7,
#                 size_min=1.0,
#                 size_max=2.0
#             )

#             # Вызываем callback
#             self.on_click_callback()
#             return True

#         return False

#     def update_particles(self, delta_time: float) -> None:
#         """
#         Обновляет систему частиц для кнопки

#         :param delta_time: Время, прошедшее с последнего кадра
#         """
#         # Вызов может быть интегрирован в основной игровой цикл
#         # для обновления всех частиц вместе
#         particle_system.update(delta_time)
