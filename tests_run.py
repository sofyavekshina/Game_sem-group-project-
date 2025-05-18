import os
import subprocess

test_files = [
    r"tests\\tests01_baselogic\\tests1_colliders.py",
    r"tests\\tests01_baselogic\\tests2_math.py",
    r"tests\\tests01_baselogic\\tests3_objects.py",
    r"tests\\tests01_baselogic\\tests4_scene.py",
    r"tests\\tests01_baselogic\\tests5_fps.py",
    r"tests\\tests01_baselogic\\tests6_utils.py",
    r"tests\\tests02_field\\tests_field.py",
    r"tests\\tests03_gen\\tests_noise.py",
    r"tests\\tests04_items\\tests_items.py",
    r"tests\\tests05_managers\\tests1_fonts.py",
    r"tests\\tests05_managers\\tests2_textures.py",
    r"tests\\tests06_tiles\\tests_tiles.py",
    r"tests\\tests07_save\\tests_save.py",
    r"tests\\tests08_engine\\tests_pyreyadapter.py",
    r"tests\\tests09_ui\\tests_abstract_ui.py",
    r"tests\\tests09_ui\\tests_buttons.py",
    r"tests\\tests09_ui\\tests_particle_system.py",
    r"tests\\tests09_ui\\tests_save_game_item.py",
    r"tests\\tests09_ui\\tests_save_game_manager.py",
    r"tests\\tests09_ui\\tests_sound_manager.py",
    r"tests\\tests09_ui\\tests_transitions.py",
    r"tests\\tests09_ui\\tests_ui.py",
    r"tests\\tests10_moving\\tests_get.py",
    r"tests\\tests11_mushrooms\\tests_creature.py",
    r"tests\\tests11_mushrooms\\tests_get_coefficient.py",
    r"tests\\tests11_mushrooms\\tests_population_manager.py",
    r"tests\\tests12_units\\tests_units.py",
]

subprocess.run(["coverage", "run", "-m", "unittest"] + test_files)

special_test_files = [
    r"tests\tests09_ui\tests_continue_menu.py",
    r"tests\tests09_ui\tests_settings_menu.py",
]

subprocess.run(["coverage", "run", "--append", "-m", "unittest"] + special_test_files)
