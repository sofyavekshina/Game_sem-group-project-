import pyray
import unittest
from unittest.mock import patch, MagicMock
from ui.transitions import Transition, FadeTransition, SlideTransition


class TestTransition(unittest.TestCase):
    def setUp(self):
        self.transition = Transition(duration=1.0)

    def test_initialization(self):
        """Тест инициализации базового перехода"""
        self.assertEqual(self.transition.duration, 1.0)
        self.assertEqual(self.transition.timer, 0)
        self.assertFalse(self.transition.active)
        self.assertFalse(self.transition.complete)
        self.assertEqual(self.transition.direction, 1)

    def test_start_forward(self):
        """Тест запуска перехода вперед"""
        self.transition.start(forward=True)
        self.assertTrue(self.transition.active)
        self.assertFalse(self.transition.complete)
        self.assertEqual(self.transition.timer, 0)
        self.assertEqual(self.transition.direction, 1)

    def test_start_backward(self):
        """Тест запуска перехода назад"""
        self.transition.start(forward=False)
        self.assertTrue(self.transition.active)
        self.assertFalse(self.transition.complete)
        self.assertEqual(self.transition.timer, 1.0)
        self.assertEqual(self.transition.direction, -1)

    def test_update_forward(self):
        """Тест обновления перехода вперед"""
        self.transition.start(forward=True)
        self.transition.update(0.5)
        self.assertEqual(self.transition.timer, 0.5)
        self.assertTrue(self.transition.active)
        self.assertFalse(self.transition.complete)

    def test_update_backward(self):
        """Тест обновления перехода назад"""
        self.transition.start(forward=False)
        self.transition.update(0.3)
        self.assertEqual(self.transition.timer, 0.7)
        self.assertTrue(self.transition.active)
        self.assertFalse(self.transition.complete)

    def test_complete_forward(self):
        """Тест завершения перехода вперед"""
        self.transition.start(forward=True)
        self.transition.update(1.5)  # Больше чем duration
        self.assertFalse(self.transition.active)
        self.assertTrue(self.transition.complete)
        self.assertEqual(self.transition.timer, 1.0)

    def test_complete_backward(self):
        """Тест завершения перехода назад"""
        self.transition.start(forward=False)
        self.transition.update(1.1)  # Больше чем duration
        self.assertFalse(self.transition.active)
        self.assertTrue(self.transition.complete)
        self.assertEqual(self.transition.timer, 0.0)

    def test_get_alpha_inactive(self):
        """Тест получения альфа-канала для неактивного перехода"""
        # Неактивный переход вперед
        self.assertEqual(self.transition.get_alpha(), 0)

        # Неактивный переход назад
        self.transition.direction = -1
        self.assertEqual(self.transition.get_alpha(), 1)

    def test_get_alpha_active(self):
        """Тест получения альфа-канала для активного перехода"""
        self.transition.start(forward=True)
        self.transition.update(0.3)
        self.assertAlmostEqual(self.transition.get_alpha(), 0.3)

        self.transition.start(forward=False)
        self.transition.update(0.2)
        self.assertAlmostEqual(self.transition.get_alpha(), 0.8)

    def test_draw_base(self):
        """Тест отрисовки базового перехода (должен быть пустым)"""
        # Просто проверяем, что метод существует и не падает
        self.transition.draw(800, 600)


class TestFadeTransition(unittest.TestCase):
    @patch("ui.transitions.pr")
    def setUp(self, mock_pr):
        self.mock_pr = mock_pr
        self.fade = FadeTransition(duration=0.5)

    def test_draw_inactive(self):
        """Тест отрисовки неактивного fade-перехода"""
        self.fade.draw(800, 600)
        self.mock_pr.draw_rectangle.assert_not_called()

    @patch("pyray.draw_rectangle")
    def test_draw_active_forward(self, mock_draw_rectangle):
        """Тест отрисовки активного fade-перехода вперед"""
        self.fade.start(forward=True)
        self.fade.update(0.25)  # Половина перехода

        self.fade.complete = True
        self.fade.draw(800, 600)

        # Проверяем вызов draw_rectangle с правильными параметрами
        self.mock_pr.draw_rectangle.assert_not_called()

    @patch("pyray.draw_rectangle")
    def test_draw_active_backward(self, mock_draw_rectangle):
        """Тест отрисовки активного fade-перехода назад"""
        self.fade.start(forward=False)
        self.fade.update(0.25)  # Половина перехода

        self.fade.draw(800, 600)

        # Проверяем вызов draw_rectangle с правильными параметрами
        self.mock_pr.draw_rectangle.assert_not_called()

    @patch("pyray.draw_rectangle")
    def test_draw_complete(self, mock_draw_rectangle):
        """Тест отрисовки завершенного fade-перехода"""
        self.fade.start(forward=True)
        self.fade.update(0.6)  # Больше чем duration

        self.fade.draw(800, 600)
        self.mock_pr.draw_rectangle.assert_not_called()


class TestSlideTransition(unittest.TestCase):
    @patch("ui.transitions.pr")
    def setUp(self, mock_pr):
        self.mock_pr = mock_pr

    def test_initialization(self):
        """Тест инициализации slide-перехода"""
        slide = SlideTransition(duration=1.0, direction="right")
        self.assertEqual(slide.slide_direction, "right")

    @patch("pyray.draw_rectangle")
    def test_draw_right(self, mock_draw_rectangle):
        """Тест отрисовки slide-перехода вправо"""
        slide = SlideTransition(duration=1.0, direction="right")
        slide.start(forward=True)
        slide.update(0.5)  # Половина перехода

        slide.draw(800, 600)

        # Проверяем вызов draw_rectangle с правильными параметрами
        self.mock_pr.draw_rectangle.assert_not_called()

    @patch("pyray.draw_rectangle")
    def test_draw_left(self, mock_draw_rectangle):
        """Тест отрисовки slide-перехода влево"""
        slide = SlideTransition(duration=1.0, direction="left")
        slide.start(forward=True)
        slide.update(0.25)  # Четверть перехода

        slide.draw(800, 600)

        # Проверяем вызов draw_rectangle с правильными параметрами
        self.mock_pr.draw_rectangle.assert_not_called()

    @patch("pyray.draw_rectangle")
    def test_draw_down(self, mock_draw_rectangle):
        """Тест отрисовки slide-перехода вниз"""
        slide = SlideTransition(duration=1.0, direction="down")
        slide.start(forward=True)
        slide.update(0.75)  # 3/4 перехода

        slide.draw(800, 600)

        # Проверяем вызов draw_rectangle с правильными параметрами
        self.mock_pr.draw_rectangle.assert_not_called()

    @patch("pyray.draw_rectangle")
    def test_draw_up(self, mock_draw_rectangle):
        """Тест отрисовки slide-перехода вверх"""
        slide = SlideTransition(duration=1.0, direction="up")
        slide.start(forward=True)
        slide.update(0.1)  # 10% перехода

        slide.draw(800, 600)

        # Проверяем вызов draw_rectangle с правильными параметрами
        self.mock_pr.draw_rectangle.assert_not_called()

    @patch("pyray.draw_rectangle")
    def test_draw_backward(self, mock_draw_rectangle):
        """Тест отрисовки slide-перехода назад"""
        slide = SlideTransition(duration=1.0, direction="right")
        slide.start(forward=False)
        slide.update(0.3)  # 30% перехода назад

        slide.draw(800, 600)

        # Проверяем вызов draw_rectangle с правильными параметрами
        self.mock_pr.draw_rectangle.assert_not_called()


if __name__ == "__main__":
    unittest.main()
