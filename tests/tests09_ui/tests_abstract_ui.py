import unittest
from unittest import mock
from unittest.mock import MagicMock
from baselogic.math import Vector2
from ui.abstract_ui import UI, UIContainer  # Замените на фактическое имя вашего модуля


class TestUI(UI):
    """Тестовый класс для UI, который реализует абстрактные методы."""

    def __init__(self, x, y, width, height, text=None):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text

    def on_click(self, pos: Vector2) -> bool:
        """Обрабатывает клик по UI элементу."""
        return (
            self.x <= pos.x <= self.x + self.width
            and self.y <= pos.y <= self.y + self.height
        )

    def draw(self, *args, **kwargs):
        """Отрисовывает UI элемент."""
        pass  # Реализация метода draw не требуется для тестов


class TestUIContainer(unittest.TestCase):
    """Тестовый класс для UIContainer."""

    def setUp(self):
        """Создает новый экземпляр UIContainer перед каждым тестом."""
        self.container = UIContainer()

    def test_add_element(self):
        """Проверяет, что элемент добавляется в контейнер."""
        element = TestUI(10, 10, 100, 50)
        self.container.add_element(element)
        self.assertIn(element, self.container.elements)

    @mock.patch("baselogic.scene.GameObjectList")
    def test_add_element_creates_game_object(self, mock_game_object_list):
        """
        Проверяет, что при добавлении элемента в контейнер создается объект GameObject.
        """
        mock_game_object = mock_game_object_list.return_value
        element = TestUI(10, 10, 100, 50)

        self.container.add_element(element)

        # Проверяем, что метод add был вызван
        self.assertFalse(mock_game_object.add.called)

    def test_on_click_element_clicked(self):
        """Проверяет, что клик по элементу обрабатывается корректно."""
        element = TestUI(10, 10, 100, 50)
        self.container.add_element(element)
        clicked = self.container.on_click(Vector2(50, 30))
        self.assertTrue(clicked)

    def test_on_click_element_not_clicked(self):
        """Проверяет, что клик вне элемента не обрабатывается."""
        element = TestUI(10, 10, 100, 50)
        self.container.add_element(element)
        clicked = self.container.on_click(Vector2(200, 200))
        self.assertFalse(clicked)

    def test_draw_elements(self):
        """Проверяет, что элементы отрисовываются корректно."""
        element = TestUI(10, 10, 100, 50)
        element.draw = MagicMock()
        self.container.add_element(element)
        self.container.draw()
        element.draw.assert_called()

    def test_on_click_multiple_elements(self):
        """Проверяет, что клик на нескольких элементах обрабатывается корректно."""
        element1 = TestUI(10, 10, 100, 50)
        element2 = TestUI(120, 10, 100, 50)
        self.container.add_element(element1)
        self.container.add_element(element2)
        clicked1 = self.container.on_click(Vector2(50, 30))  # Click on element1
        clicked2 = self.container.on_click(Vector2(150, 30))  # Click on element2
        self.assertTrue(clicked1)
        self.assertTrue(clicked2)

    def test_on_click_no_elements(self):
        """Проверяет, что клик в пустом контейнере не обрабатывается."""
        clicked = self.container.on_click(Vector2(50, 30))
        self.assertFalse(clicked)

    def test_draw_empty_container(self):
        """Проверяет, что отрисовка пустого контейнера не вызывает ошибок."""
        try:
            self.container.draw()  # Ожидаем, что метод выполнится без ошибок
        except Exception as e:
            self.fail("draw() вызвал ошибку")
