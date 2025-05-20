# import unittest
# from unittest.mock import MagicMock, patch
# import math
# import random
# from typing import Tuple
# import pyray
# from ui.abstract_ui import UIParams
# from ui.ui import (
#     Particle,
#     ParticleSystem,
#     Text,
#     Block,
#     Slider,
#     Button,
#     particle_system
# )

# class TestParticle(unittest.TestCase):
#     def setUp(self):
#         self.color = (255, 255, 255, 255)
#         self.velocity = (10.0, -5.0)
#         self.particle = Particle(100.0, 100.0, self.color, self.velocity, 1.0, 2.0, 9.8)

#     @patch('pyray.draw_circle')
#     def test_draw(self, mock_draw):
#         self.particle.draw()
#         mock_draw.assert_called_once_with(100, 100, 2.0, self.color)

#     def test_update(self):
#         # Test particle movement
#         alive = self.particle.update(0.1)
#         self.assertTrue(alive)
#         self.assertAlmostEqual(self.particle.x, 101.0)
#         self.assertAlmostEqual(self.particle.y, 99.5)
        
#         # Test gravity effect
#         self.assertAlmostEqual(self.particle.velocity[0], 10.0)
#         self.assertAlmostEqual(self.particle.velocity[1], -4.02)  # -5.0 + (9.8 * 0.1)
        
#         # Test lifetime and alpha
#         self.assertAlmostEqual(self.particle.lifetime, 0.9)
#         self.assertEqual(self.particle.color[3], 229)  # 255 * 0.9
        
#         # Test particle death
#         alive = self.particle.update(1.0)
#         self.assertFalse(alive)

# class TestParticleSystem(unittest.TestCase):
#     def setUp(self):
#         self.system = ParticleSystem()
#         self.color = (255, 0, 0, 255)
#         self.particle = Particle(0, 0, self.color, (0, 0), 1.0)

#     def test_add_particle(self):
#         self.system.add_particle(self.particle)
#         self.assertEqual(len(self.system.particles), 1)
#         self.assertEqual(self.system.particles[0], self.particle)

#     @patch('random.uniform')
#     @patch('random.random')
#     def test_create_particles_burst(self, mock_random, mock_uniform):
#         # Mock random functions
#         mock_random.return_value = 0.5  # For angle
#         mock_uniform.side_effect = [
#             100.0,  # speed
#             0.5,    # lifetime
#             2.0,    # size
#         ]
        
#         self.system.create_particles_burst(100, 100, self.color, count=1)
#         self.assertEqual(len(self.system.particles), 1)
        
#         # Check particle parameters
#         p = self.system.particles[0]
#         self.assertEqual(p.x, 100)
#         self.assertEqual(p.y, 100)
#         self.assertEqual(p.color, self.color)
#         self.assertAlmostEqual(p.velocity[0], 100.0 * math.cos(math.pi))
#         self.assertAlmostEqual(p.velocity[1], 100.0 * math.sin(math.pi))
#         self.assertEqual(p.lifetime, 0.5)
#         self.assertEqual(p.size, 2.0)

#     @patch('random.uniform')
#     def test_create_directional_burst(self, mock_uniform):
#         mock_uniform.side_effect = [
#             0.1,  # angle variance
#             100.0,  # speed
#             0.5,    # lifetime
#             2.0,    # size
#             1.0, 1.0  # offsets
#         ]
        
#         direction = math.pi / 2  # 90 degrees (down)
#         self.system.create_directional_burst(100, 100, self.color, direction, count=1)
#         self.assertEqual(len(self.system.particles), 1)
        
#         p = self.system.particles[0]
#         self.assertEqual(p.x, 101.0)
#         self.assertEqual(p.y, 101.0)
#         self.assertAlmostEqual(p.velocity[0], 0.0, delta=0.1)
#         self.assertGreater(p.velocity[1], 0)  # Moving down

#     def test_update(self):
#         self.system.add_particle(self.particle)
#         self.system.update(0.5)
#         self.assertEqual(len(self.system.particles), 1)
        
#         # Particle should die after 1.0 seconds
#         self.system.update(0.6)
#         self.assertEqual(len(self.system.particles), 0)

#     @patch.object(Particle, 'draw')
#     def test_draw(self, mock_draw):
#         self.system.add_particle(self.particle)
#         self.system.draw()
#         mock_draw.assert_called_once()

#     def test_clear(self):
#         self.system.add_particle(self.particle)
#         self.system.clear()
#         self.assertEqual(len(self.system.particles), 0)

# class TestText(unittest.TestCase):
#     def setUp(self):
#         params = UIParams(100, 100, 200, 50)
#         self.text = Text(params, "Test", 20, (255, 255, 255, 255))

#     @patch('pyray.draw_text')
#     def test_draw_default_font(self, mock_draw):
#         self.text.draw()
#         mock_draw.assert_called_once_with("Test", 100, 115, 20, (255, 255, 255, 255))

#     @patch('pyray.draw_text_ex')
#     def test_draw_custom_font(self, mock_draw):
#         custom_font = MagicMock()
#         params = UIParams(100, 100, 200, 50)
#         text = Text(params, "Test", 20, (255, 255, 255, 255), custom_font)
#         text.draw()
#         mock_draw.assert_called_once()

# class TestBlock(unittest.TestCase):
#     def setUp(self):
#         params = UIParams(100, 100, 200, 50)
#         self.block = Block(params, (255, 0, 0, 255))

#     @patch('pyray.draw_rectangle')
#     def test_draw(self, mock_draw):
#         self.block.draw()
#         mock_draw.assert_called_once_with(100, 100, 200, 50, (255, 0, 0, 255))

# class TestSlider(unittest.TestCase):
#     def setUp(self):
#         params = UIParams(100, 100, 300, 40)
#         self.callback = MagicMock()
#         self.slider = Slider(params, "Volume", 0, 100, 50, 20, (0, 255, 0, 255), self.callback)

#     def test_initial_state(self):
#         self.assertEqual(self.slider.current_value, 50)
#         self.assertEqual(self.slider.knob_x, 100 + self.slider.label_width + 20 + 150)  # 50% of slider_width

#     @patch('pyray.get_mouse_position')
#     def test_update_hover(self, mock_mouse_pos):
#         mock_mouse_pos.return_value = pyray.Vector2(self.slider.knob_x, self.slider.knob_y)
#         self.slider.update(0.1)
#         self.assertTrue(self.slider.is_hovered)
#         self.assertGreater(self.slider.hover_alpha, 0)

#     @patch('pyray.get_mouse_position')
#     @patch('pyray.is_mouse_button_down')
#     def test_update_dragging(self, mock_mouse_down, mock_mouse_pos):
#         mock_mouse_down.return_value = True
#         mock_mouse_pos.return_value = pyray.Vector2(self.slider.knob_x + 50, self.slider.knob_y)
        
#         old_value = self.slider.current_value
#         self.slider.update(0.1)
        
#         self.assertTrue(self.slider.is_dragging)
#         self.assertNotEqual(self.slider.current_value, old_value)
#         self.callback.assert_called()

#     @patch('pyray.draw_text')
#     @patch('pyray.draw_rectangle_rounded')
#     @patch('pyray.draw_circle')
#     def test_draw(self, mock_circle, mock_rect, mock_text):
#         self.slider.draw()
#         self.assertEqual(mock_rect.call_count, 2)  # Track and fill
#         mock_circle.assert_called_once()  # Knob
#         mock_text.assert_called()  # Label and value

#     @patch('pyray.get_mouse_position')
#     def test_handle_click(self, mock_mouse_pos):
#         mock_mouse_pos.return_value = (self.slider.slider_x + 50, self.slider.slider_y)
#         result = self.slider.handle_click((self.slider.slider_x + 50, self.slider.slider_y))
#         self.assertTrue(result)
#         self.callback.assert_called()

# class TestButton(unittest.TestCase):
#     def setUp(self):
#         params = UIParams(100, 100, 200, 50)
#         self.callback = MagicMock()
#         self.button = Button(params, "Click me", 20, (255, 255, 255, 255), (0, 0, 255, 255), 2, self.callback)

#     @patch('pyray.get_mouse_position')
#     def test_update_hover(self, mock_mouse_pos):
#         mock_mouse_pos.return_value = pyray.Vector2(150, 125)  # Center of button
#         self.button.update(0.1)
#         self.assertTrue(self.button.is_hovered)
#         self.assertGreater(self.button.hover_alpha, 0)

#     @patch('pyray.get_mouse_position')
#     @patch('pyray.is_mouse_button_pressed')
#     def test_update_click(self, mock_mouse_pressed, mock_mouse_pos):
#         mock_mouse_pos.return_value = pyray.Vector2(150, 125)
#         mock_mouse_pressed.return_value = True
#         self.button.update(0.1)
#         self.assertTrue(self.button.is_clicked)
#         self.assertLess(self.button.click_scale, 1.0)

#     @patch('pyray.draw_text')
#     @patch('pyray.draw_rectangle_lines_ex')
#     def test_draw(self, mock_rect, mock_text):
#         self.button.draw()
#         mock_rect.assert_called_once()
#         mock_text.assert_called_once()

#     def test_handle_click(self):
#         result = self.button.handle_click((150, 125))
#         self.assertTrue(result)
#         self.callback.assert_called_once()

# if __name__ == '__main__':
#     unittest.main()