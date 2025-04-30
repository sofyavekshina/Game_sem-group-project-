import pyray as pr
from ui_manager import UIManager
from baselogic.math import Vector2

def main():
    """
    Главная функция приложения.
    """
    # Инициализация окна
    screen_width = 800
    screen_height = 600
    pr.init_window(screen_width, screen_height, "Star MSHP")
    pr.set_target_fps(60)
    
    # Создаем менеджер UI
    ui_manager = UIManager(screen_width, screen_height)
    
    # Основной цикл приложения
    while not pr.window_should_close():
        # Обновление
        ui_manager.update()
        
        # Отрисовка
        pr.begin_drawing()
        ui_manager.draw()
        pr.end_drawing()
    
    # Завершение работы
    pr.close_window()

if __name__ == "__main__":
    main()
