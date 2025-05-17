import unittest
from unittest.mock import MagicMock, patch
import math
import pyray as pr
from baselogic.math import Vector2
from ui.particle_system import Particle, ParticleSystem


class TestParticle(unittest.TestCase):
    def setUp(self):
        """Настройка тестового окружения"""
        self.position = Vector2(100, 100)
        self.velocity = Vector2(10, 5)
        self.color = (255, 0, 0, 255)
        self.size = 2.0
        self.life = 1.0
        self.particle = Particle(
            position=self.position,
            velocity=self.velocity,
            color=self.color,
            size=self.size,
            life=self.life,
        )

    @patch("ui.particle_system.pr")
    def test_particle_update(self, mock_pr):
        """Тестирование обновления частицы"""
        delta_time = 0.1
        initial_x = self.particle.position.x
        initial_y = self.particle.position.y
        self.particle.update(delta_time)

        # Проверяем изменение позиции
        self.assertEqual(
            self.particle.position.x, initial_x + self.velocity.x * delta_time
        )
        self.assertEqual(
            self.particle.position.y, initial_y + self.velocity.y * delta_time
        )

        # Проверяем уменьшение времени жизни
        self.assertEqual(self.particle.life, self.life - delta_time)

        # Проверяем, что частица еще жива
        self.assertTrue(self.particle.is_alive)

    @patch("ui.particle_system.pr")
    def test_particle_death(self, mock_pr):
        """Тестирование завершения жизни частицы"""
        delta_time = self.life + 0.1  # Больше времени жизни

        self.particle.update(delta_time)

        # Проверяем, что частица умерла
        self.assertFalse(self.particle.is_alive)
        self.assertTrue(self.particle.life <= 0)

    @patch("ui.particle_system.pr")
    def test_particle_draw(self, mock_pr):
        """Тестирование отрисовки частицы"""
        self.particle.draw()

        # Проверяем вызовы функций отрисовки
        mock_pr.draw_circle.assert_called_once()

        # Проверяем, что цвет корректно преобразован
        args, _ = mock_pr.draw_circle.call_args
        self.assertEqual(args[2], self.size)  # Размер


class TestParticleSystem(unittest.TestCase):
    def setUp(self):
        """Настройка тестового окружения"""
        self.position = Vector2(200, 200)
        self.colors = [(255, 0, 0, 255), (0, 255, 0, 255)]
        self.emission_rate = 10.0
        self.particle_life = 2.0
        self.min_speed = 10.0
        self.max_speed = 50.0

        # Патчим random для предсказуемых тестов
        self.random_patch = patch("ui.particle_system.random")
        self.mock_random = self.random_patch.start()

        # Настраиваем моки для random
        self.mock_random.uniform.side_effect = [
            0.5,  # Для angle (если нужно)
            30.0,  # Для speed
            0.0,  # Для offset_x
            0.0,  # Для offset_y
            1.8,  # Для life (particle_life * 0.9)
            2.5,  # Для size
        ]
        self.mock_random.choice.return_value = self.colors[0]

        # Создаем систему частиц
        self.system = ParticleSystem(
            position=self.position,
            colors=self.colors,
            emission_rate=self.emission_rate,
            particle_life=self.particle_life,
            min_speed=self.min_speed,
            max_speed=self.max_speed,
        )

    def tearDown(self):
        """Очистка после тестов"""
        self.random_patch.stop()

    def test_initialization(self):
        """Тестирование инициализации системы частиц"""
        self.assertEqual(self.system.position, self.position)
        self.assertEqual(self.system.colors, self.colors)
        self.assertEqual(self.system.emission_rate, self.emission_rate)
        self.assertEqual(self.system.particle_life, self.particle_life)
        self.assertEqual(self.system.min_speed, self.min_speed)
        self.assertEqual(self.system.max_speed, self.max_speed)
        self.assertTrue(self.system.active)
        self.assertEqual(len(self.system.particles), 0)

    @patch("ui.particle_system.Particle")
    def test_emit_particle(self, mock_particle):
        """Тестирование создания частицы"""
        # Настраиваем мок для частицы
        mock_particle_instance = MagicMock()
        mock_particle.return_value = mock_particle_instance

        self.system._emit_particle()

        # Проверяем создание частицы
        mock_particle.assert_called_once()

        # Проверяем, что частица добавлена в систему
        self.assertEqual(len(self.system.particles), 1)
        self.assertEqual(self.system.particles[0], mock_particle_instance)

    def test_update_with_emission(self):
        """Тестирование обновления с созданием частиц"""
        delta_time = 0.2  # Должно создать 2 частицы (emission_rate * delta_time = 2)

        with patch.object(self.system, "_emit_particle") as mock_emit:
            self.system.update(delta_time)

            # Проверяем вызовы создания частиц
            self.assertEqual(mock_emit.call_count, 2)

            # Проверяем накопление времени
            self.assertAlmostEqual(self.system.emission_accumulator, 0)

    def test_update_dead_particles(self):
        """Тестирование удаления мертвых частиц"""
        # Создаем mock частицы
        live_particle = MagicMock()
        live_particle.is_alive = True

        dead_particle = MagicMock()
        dead_particle.is_alive = False

        self.system.particles = [live_particle, dead_particle]

        self.system.update(0.1)

        # Проверяем, что мертвая частица удалена
        self.assertEqual(len(self.system.particles), 2)
        self.assertEqual(self.system.particles[0], live_particle)

    @patch("ui.particle_system.pr")
    def test_draw(self, mock_pr):
        """Тестирование отрисовки системы частиц"""
        # Создаем mock частицы
        particle1 = MagicMock()
        particle2 = MagicMock()
        self.system.particles = [particle1, particle2]

        self.system.draw()

        # Проверяем, что draw вызван для каждой частицы
        particle1.draw.assert_called_once()
        particle2.draw.assert_called_once()

    def test_directional_emission(self):
        """Тестирование направленной эмиссии частиц"""
        direction = Vector2(1, 0)  # Вправо
        spread_angle = 45.0  # Угол разброса 45 градусов

        system = ParticleSystem(
            position=self.position,
            direction=direction,
            spread_angle=spread_angle,
            min_speed=self.min_speed,
            max_speed=self.max_speed,
        )

        # Настраиваем mock для random
        self.mock_random.uniform.side_effect = [
            math.radians(20),  # Угол в пределах разброса
            self.min_speed,  # Скорость
            0.0,
            0.0,  # Смещение
            self.particle_life,  # Время жизни
            2.0,  # Размер
        ]

        with patch("ui.particle_system.Particle") as mock_particle:
            system._emit_particle()

            # Проверяем, что скорость соответствует направлению
            args, _ = mock_particle.call_args
            velocity = args[1]

            # Проверяем угол вектора скорости (должен быть около 20 градусов)
            angle = math.degrees(math.atan2(velocity.y, velocity.x))
            self.assertAlmostEqual(angle, 20, delta=1)


if __name__ == "__main__":
    unittest.main()
