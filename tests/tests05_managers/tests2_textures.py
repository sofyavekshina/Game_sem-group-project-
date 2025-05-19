# """Тестирование файла textures.py"""

# import unittest
# import pyray

# from managers.textures import TextureManager


# class Tests2TextureManager(unittest.TestCase):
#     """Тестирование класса TextureManager"""

#     def setUp(self):
#         """Код, выполняемый перед каждым тестом"""

#         pyray.set_trace_log_level(pyray.LOG_NONE)
#         pyray.init_window(10, 10, "test window")
#         self.object: TextureManager = TextureManager()
#         self.object._TextureManager__textures = {}

#     def tearDown(self):
#         """Код, выполняемый после каждого теста"""

#         pyray.close_window()

#     def test01__init__(self):
#         """Тестирование метода __init__"""

#         self.object = TextureManager()
#         self.assertTrue(
#             self.object._TextureManager__textures == {},
#             "Неправильный ответ на тесте 1, в методе __init__ (TextureManager)",
#         )

#     def test02__init__(self):
#         """Тестирование метода __init__"""

#         image = pyray.load_image(r"tests\apple.png")
#         texture = pyray.load_texture_from_image(image)
#         self.object = TextureManager()
#         image = pyray.load_image(r"tests\apple.png")
#         texture = pyray.load_texture_from_image(image)
#         pyray.unload_image(image)
#         self.object._TextureManager__textures = {r"tests\apple.png": texture}
#         self.assertTrue(
#             self.object._TextureManager__textures[r"tests\apple.png"] is not None,
#             "Неправильный ответ на тесте 2, в методе __init__ (TextureManager)",
#         )

#     def test03__del__(self):
#         """Тестирование метода __del__"""

#         self.object = TextureManager()
#         image = pyray.load_image(r"tests\apple.png")
#         texture = pyray.load_texture_from_image(image)
#         pyray.unload_image(image)
#         self.object._TextureManager__textures = {r"tests\apple.png": texture}
#         del self.object
#         self.assertFalse(
#             hasattr(self, "object"),
#             "Неправильный ответ на тесте 3, в методе __del__ (TextureManager)",
#         )

#     def test04__del__(self):
#         """Тестирование метода __del__"""

#         self.object = TextureManager()
#         del self.object
#         self.assertFalse(
#             hasattr(self, "object"),
#             "Неправильный ответ на тесте 4, в методе __del__ (TextureManager)",
#         )

#     def test05_load(self):
#         """Тестирование метода load"""

#         self.object.load(r"tests\apple.png")
#         self.assertTrue(
#             self.object._TextureManager__textures[r"tests\apple.png"] is not None,
#             "Неправильный ответ на тесте 5, в методе load (TextureManager)",
#         )

#     def test06_load(self):
#         """Тестирование метода load"""

#         self.object.load(r"tests\apple.png")
#         self.object.load(r"tests\apple.png")
#         self.assertTrue(
#             self.object._TextureManager__textures[r"tests\apple.png"] is not None,
#             "Неправильный ответ на тесте 6, в методе load (TextureManager)",
#         )

#     def test07__getitem__(self):
#         """Тестирование метода __getitem__"""

#         self.object.load(r"tests\apple.png")
#         self.assertTrue(
#             self.object[r"tests\apple.png"] is not None,
#             "Неправильный ответ на тесте 7, в методе __getitem__ (TextureManager)",
#         )

#     def test08__getitem__(self):
#         """Тестирование метода __getitem__"""

#         self.object.load(r"tests\apple.png")
#         self.object.load(r"tests\apple.png")
#         self.assertTrue(
#             self.object[r"tests\apple.png"] is not None,
#             "Неправильный ответ на тесте 8, в методе __getitem__ (TextureManager)",
#         )

#     def test09__setitem__(self):
#         """Тестирование метода __setitem__"""

#         image = pyray.load_image(r"tests\apple.png")
#         texture = pyray.load_texture_from_image(image)
#         self.object[r"tests\apple.png"] = texture
#         pyray.unload_image(image)
#         self.assertTrue(
#             self.object[r"tests\apple.png"] is not None,
#             "Неправильный ответ на тесте 9, в методе __setitem__ (TextureManager)",
#         )

#     def test10__setitem__(self):
#         """Тестирование метода __setitem__"""

#         image = pyray.load_image(r"tests\apple.png")
#         texture = pyray.load_texture_from_image(image)
#         pyray.unload_image(image)
#         self.object[r"tests\apple.png"] = texture
#         self.object[r"tests\apple.png"] = texture
#         self.assertTrue(
#             self.object[r"tests\apple.png"] is not None,
#             "Неправильный ответ на тесте 10, в методе __setitem__ (TextureManager)",
#         )


# if __name__ == "__main__":
#     unittest.main()
