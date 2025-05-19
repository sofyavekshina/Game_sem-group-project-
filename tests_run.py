import os
import subprocess

# Определяем функцию для создания путей к файлам
def get_test_file_path(*args):
    return os.path.join(*args)

# Список тестовых файлов
# test_files = [
#     get_test_file_path("tests", "tests01_baselogic", "tests1_colliders.py"),
#     get_test_file_path("tests", "tests01_baselogic", "tests2_math.py"),
#     get_test_file_path("tests", "tests01_baselogic", "tests3_objects.py"),
#     get_test_file_path("tests", "tests01_baselogic", "tests4_scene.py"),
#     get_test_file_path("tests", "tests01_baselogic", "tests5_fps.py"),
#     get_test_file_path("tests", "tests01_baselogic", "tests6_utils.py"),
#     get_test_file_path("tests", "tests02_field", "tests_field.py"),
#     get_test_file_path("tests", "tests03_gen", "tests_noise.py"),
#     get_test_file_path("tests", "tests04_items", "tests_items.py"),
#     get_test_file_path("tests", "tests05_managers", "tests1_fonts.py"),
#     get_test_file_path("tests", "tests05_managers", "tests2_textures.py"),
#     get_test_file_path("tests", "tests06_tiles", "tests_tiles.py"),
#     get_test_file_path("tests", "tests07_save", "tests_save.py"),
#     get_test_file_path("tests", "tests08_engine", "tests_pyreyadapter.py"),
#     get_test_file_path("tests", "tests09_ui", "tests_abstract_ui.py"),
#     get_test_file_path("tests", "tests09_ui", "tests_buttons.py"),
#     get_test_file_path("tests", "tests09_ui", "tests_particle_system.py"),
#     get_test_file_path("tests", "tests09_ui", "tests_save_game_item.py"),
#     get_test_file_path("tests", "tests09_ui", "tests_save_game_manager.py"),
#     get_test_file_path("tests", "tests09_ui", "tests_sound_manager.py"),
#     get_test_file_path("tests", "tests09_ui", "tests_transitions.py"),
#     get_test_file_path("tests", "tests09_ui", "tests_ui.py"),
#     get_test_file_path("tests", "tests10_moving", "tests_get.py"),
#     get_test_file_path("tests", "tests11_mushrooms", "tests_creature.py"),
#     get_test_file_path("tests", "tests11_mushrooms", "tests_get_coefficient.py"),
#     get_test_file_path("tests", "tests11_mushrooms", "tests_population_manager.py"),
#     get_test_file_path("tests", "tests12_units", "tests_units.py"),
# ]

# print("Первый запуск тестов:", test_files)
# # Запуск тестов с покрытием
# subprocess.run(["coverage", "run", "-m", "unittest"] + test_files)

# Список специальных тестовых файлов
special_test_files = [
    get_test_file_path("tests", "tests09_ui", "tests_continue_menu.py"),
    get_test_file_path("tests", "tests09_ui", "tests_settings_menu.py"),
]
print("Второй запуск тестов", special_test_files)

# Запуск специальных тестов с добавлением к покрытию
subprocess.run(["coverage", "run", "--append", "-m", "unittest"] + special_test_files)
