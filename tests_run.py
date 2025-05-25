import os
import subprocess

def get_test_file_path(*args):
    return os.path.join(*args)

test_files = [
    get_test_file_path("tests", "tests01_baselogic", "tests1_colliders.py"),
    get_test_file_path("tests", "tests01_baselogic", "tests2_math.py"),
    get_test_file_path("tests", "tests01_baselogic", "tests3_objects.py"),
    get_test_file_path("tests", "tests01_baselogic", "tests4_scene.py"),
    get_test_file_path("tests", "tests01_baselogic", "tests5_fps.py"),
    get_test_file_path("tests", "tests01_baselogic", "tests6_utils.py"),
    get_test_file_path("tests", "tests02_field", "tests_field.py"),
    get_test_file_path("tests", "tests03_gen", "tests_noise.py"),
    get_test_file_path("tests", "tests04_items", "tests_items.py"),
    get_test_file_path("tests", "tests05_managers", "tests1_fonts.py"),
    get_test_file_path("tests", "tests05_managers", "tests2_textures.py"),
    get_test_file_path("tests", "tests06_tiles", "tests_tiles.py"),
    get_test_file_path("tests", "tests07_save", "tests_save.py"),
    get_test_file_path("tests", "tests08_engine", "tests_pyreyadapter.py"),
    get_test_file_path("tests", "tests09_ui", "tests_abstract_ui.py"),
    get_test_file_path("tests", "tests09_ui", "tests_buttons.py"),
    get_test_file_path("tests", "tests09_ui", "tests_particle_system.py"),
    get_test_file_path("tests", "tests09_ui", "tests_save_game_item.py"),
    get_test_file_path("tests", "tests09_ui", "tests_save_game_manager.py"),
    get_test_file_path("tests", "tests09_ui", "tests_sound_manager.py"),
    get_test_file_path("tests", "tests09_ui", "tests_transitions.py"),
    get_test_file_path("tests", "tests09_ui", "tests_ui.py"),
    get_test_file_path("tests", "tests10_moving", "tests_get.py"),
    get_test_file_path("tests", "tests11_mushrooms", "tests_creature.py"),
    get_test_file_path("tests", "tests11_mushrooms", "tests_get_coefficient.py"),
    get_test_file_path("tests", "tests11_mushrooms", "tests_population_manager.py"),
    get_test_file_path("tests", "tests12_units", "tests_units.py"),
    get_test_file_path("tests", "tests12_units", "tests_inventory.py"),
]

subprocess.run(["coverage", "run", "-m", "unittest"] + test_files)

special_test_files = [
    get_test_file_path("tests", "tests09_ui", "tests_continue_menu.py"),
    get_test_file_path("tests", "tests09_ui", "tests_settings_menu.py"),
]

subprocess.run(["coverage", "run", "--append", "-m", "unittest"] + special_test_files)

subprocess.run(["coverage", "report"])

subprocess.run(["coverage", "html"])

def find_test_files(directory):
    test_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.py'):
                test_files.append(os.path.join(root, file))
    return test_files

directory_path = 'tests'
test_files = find_test_files(directory_path)

test_files.remove(r'tests\tests09_ui\tests_continue_menu.py')
test_files.remove(r'tests\tests09_ui\tests_settings_menu.py')

# Запускаем основную группу тестов
subprocess.run(['coverage', 'run', '-m', 'unittest'] + test_files)

special_test_files = [
    r'tests\tests09_ui\tests_continue_menu.py',
    r'tests\tests09_ui\tests_settings_menu.py'
]
subprocess.run(['coverage', 'run', '--append', '-m', 'unittest'] + special_test_files)

