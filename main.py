import os
import pyray
from scenes.scene_manager import SceneManager
from scenes.main_menu import MainMenuScene
from scenes.settings_menu import SettingsMenuScene
from scenes.game_scene import GameScene
from scenes.load_game_scene import LoadGameScene

def main():
    SCREEN_WIDTH = 1024
    SCREEN_HEIGHT = 768
    WINDOW_TITLE = "StarMSHP"
    FPS = 60
    
    pyray.init_window(SCREEN_WIDTH, SCREEN_HEIGHT, WINDOW_TITLE)
    pyray.set_target_fps(FPS)
    
    scene_manager = SceneManager()
    scene_manager.initialize(SCREEN_WIDTH, SCREEN_HEIGHT)
    
    scene_manager.register_scene("main_menu", MainMenuScene)
    scene_manager.register_scene("settings", SettingsMenuScene)
    scene_manager.register_scene("game", GameScene)
    scene_manager.register_scene("load_game", LoadGameScene)
    
    scene_manager.set_active_scene("main_menu")
    
    while not pyray.window_should_close():
        delta_time = pyray.get_frame_time()
        
        scene_manager.update(delta_time)
        
        pyray.begin_drawing()
        
        scene_manager.draw()
        
        pyray.end_drawing()
    
    # Освобождаем ресурсы шрифта перед закрытием
    custom_font = scene_manager.get_font()
    if custom_font:
        pyray.unload_font(custom_font)
    
    pyray.close_window()

if __name__ == "__main__":
    main()
