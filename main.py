import pyray as pr
from ui_manager import UIManager
import traceback

# Глобальная переменная для доступа к UI manager из EventManager
ui_manager_instance = None

def main():
    """
    Главная функция приложения.
    """
    try:
        # Инициализация окна
        screen_width = 800
        screen_height = 600
        
        pr.init_window(screen_width, screen_height, "Star MSHP")
        pr.set_target_fps(60)
        
        # Отключаем стандартное поведение ESC (закрытие окна)
        pr.set_exit_key(0)  # 0 означает, что никакая клавиша не будет закрывать окно
        # Создаем менеджер UI
        try:
            # Расширенная трассировка для отладки
            print("Начинаем создание UIManager...")
            ui_manager = UIManager(screen_width, screen_height)
            print("UIManager успешно создан")
            
            # Делаем UI manager доступным глобально для EventManager
            global ui_manager_instance
            ui_manager_instance = ui_manager
        except Exception as e:
            # Обработка ошибок при создании UI Manager
            print(f"Критическая ошибка при создании UIManager: {e}")
            traceback.print_exc()  # Полная трассировка стека ошибки
            try:
                pr.begin_drawing()
                pr.clear_background(pr.BLACK)
                pr.draw_text(f"Ошибка инициализации: {e}", 10, 10, 20, pr.RED)
                pr.end_drawing()
                pr.wait_time(3)
            except:
                pass
            pr.close_window()
            return
        
        # Для отображения сообщений об ошибках
        error_message = None
        error_timer = 0
        
        # Основной цикл приложения
        while not pr.window_should_close():
            try:
                # Обновление с контролем исключений
                try:
                    ui_manager.update()
                except Exception as e:
                    error_message = f"Ошибка обновления: {e}"
                    error_timer = 3  # Показываем сообщение 3 секунды
                    print(f"Ошибка в методе update: {e}")
                    traceback.print_exc()
                
                # Отрисовка с контролем исключений
                try:
                    pr.begin_drawing()
                    ui_manager.draw()
                    
                    # Если есть сообщение об ошибке, показываем его
                    if error_message and error_timer > 0:
                        pr.draw_rectangle(0, screen_height - 30, screen_width, 30, pr.fade(pr.BLACK, 0.8))
                        pr.draw_text(error_message, 10, screen_height - 25, 20, pr.RED)
                        error_timer -= pr.get_frame_time()
                    pr.end_drawing()
                except Exception as e:
                    # В случае ошибки отрисовки
                    print(f"Ошибка в методе draw: {e}")
                    traceback.print_exc()
                    
                    try:
                        pr.begin_drawing()
                        pr.clear_background(pr.BLACK)
                        pr.draw_text(f"Ошибка отрисовки: {e}", 10, 10, 20, pr.RED)
                        pr.end_drawing()
                    except:
                        pass
                
            except Exception as e:
                # Глобальный обработчик для любых других ошибок в цикле
                print(f"Критическая ошибка в главном цикле: {e}")
                traceback.print_exc()
        
        # Завершение работы
        pr.close_window()
        
    except Exception as e:
        # Глобальный обработчик для всего приложения
        print(f"Критическая ошибка приложения: {e}")
        traceback.print_exc()
        
        # Пытаемся корректно закрыть окно, если оно открыто
        try:
            if pr.is_window_ready():
                pr.close_window()
        except:
            pass

if __name__ == "__main__":
    main()