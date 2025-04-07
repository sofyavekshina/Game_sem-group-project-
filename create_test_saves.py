"""
Этот скрипт создает примеры файлов сохранений для тестирования функции загрузки игры.
"""
from baselogic.save_system import SaveSystem
import datetime
import time
import os

def create_test_saves():
    print("Создание тестовых файлов сохранений...")
    
    save_system = SaveSystem()
    
    if not os.path.exists(save_system.SAVE_DIR):
        os.makedirs(save_system.SAVE_DIR)
        print(f"Создана директория сохранений: {save_system.SAVE_DIR}")
    
    save_system.save_game(
        name="Обучение завершено",
        game_data={"level": 1, "score": 500, "position": [100, 200]},
        play_time=1800.0
    )
    print("Создано сохранение 1: Обучение завершено (30 минут)")
    
    time.sleep(1)
    
    save_system.save_game(
        name="Пояс астероидов",
        game_data={"level": 3, "score": 7500, "position": [400, 300]},
        play_time=7200.0
    )
    print("Создано сохранение 2: Пояс астероидов (2 часа)")
    
    time.sleep(1)
    
    save_system.save_game(
        name="Глубокий космос",
        game_data={"level": 8, "score": 25000, "position": [500, 400]},
        play_time=18000.0
    )
    print("Создано сохранение 3: Глубокий космос (5 часов)")
    
    time.sleep(1)
    
    save_system.save_game(
        name="Орбита Юпитера",
        game_data={"level": 12, "score": 42500, "position": [600, 300]},
        play_time=25200.0
    )
    print("Создано сохранение 4: Орбита Юпитера (7 часов)")
    
    time.sleep(1)
    
    save_system.save_game(
        name="Кольца Сатурна",
        game_data={"level": 15, "score": 58700, "position": [700, 400]},
        play_time=32400.0
    )
    print("Создано сохранение 5: Кольца Сатурна (9 часов)")
    
    time.sleep(1)
    
    save_system.save_game(
        name="Спутник Титан",
        game_data={"level": 20, "score": 75300, "position": [800, 500]},
        play_time=43200.0
    )
    print("Создано сохранение 6: Спутник Титан (12 часов)")
    
    time.sleep(1)
    
    save_system.save_game(
        name="Уран",
        game_data={"level": 25, "score": 92600, "position": [900, 600]},
        play_time=54000.0
    )
    print("Создано сохранение 7: Уран (15 часов)")
    
    time.sleep(1)
    
    save_system.save_game(
        name="Нептун",
        game_data={"level": 30, "score": 110800, "position": [1000, 700]},
        play_time=64800.0
    )
    print("Создано сохранение 8: Нептун (18 часов)")
    
    time.sleep(1)
    
    save_system.save_game(
        name="Плутон",
        game_data={"level": 35, "score": 128500, "position": [1100, 800]},
        play_time=75600.0
    )
    print("Создано сохранение 9: Плутон (21 час)")
    
    time.sleep(1)
    
    save_system.save_game(
        name="Пояс Койпера",
        game_data={"level": 40, "score": 145200, "position": [1200, 900]},
        play_time=86400.0
    )
    print("Создано сохранение 10: Пояс Койпера (24 часа)")
    
    saves = save_system.get_all_saves()
    print(f"\nСоздано {len(saves)} тестовых сохранений:")
    for save in saves:
        print(f"- {save.name} (ID: {save.save_id}, Создано: {save.format_date()}, " 
              f"Время игры: {save.format_play_time()})")

if __name__ == "__main__":
    create_test_saves()