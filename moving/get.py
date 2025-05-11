import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from raylib import colors
import subprocess
import g_field  # <- ТЕСТОВОЕ ПОЛЕ, ЗАМЕНИТЬ НА ОСНОВНОЕ, КОГДА ПОЯВИТСЯ
from baselogic.math import Vector2, Vector2Int

class File:
    def __init__(self):
        with open("command.txt", 'w') as file: pass
        self.print_file = open("command.txt", "a+", encoding='utf-8')
    
    def __del__(self):
        self.print_file.close()

    def read_coordinate(self):
        input_file = open("path.txt", "r+", encoding='utf-8')
        line = input_file.readline()
        while line == "" or line == "\n": 
            line = input_file.readline()
        coordinates = list(map(int, line.split()))
        if coordinates[0] == -1:
            return -1
        vector = Vector2Int(coordinates[0], coordinates[1])
        input_file.close()
        return vector

    def read_path(self):
        answer = []
        input_file = open("path.txt", "r+", encoding='utf-8')
        line = input_file.readline()
        while line != "end\n" and line != "end": 
            while line == "" or line == "\n": line = input_file.readline()
            if line == "end" or line == "end\n":
                break
            coordinates = list(map(int, line.split()))
            if coordinates[0] == -1:
                return [-1]
            vector = Vector2Int(coordinates[0], coordinates[1])
            answer.append(vector)
            line = input_file.readline()
        input_file.close()
        return answer
        #print('read', string, '\n')
        
    def write_command(self, string):
        if (string[:4] == "path" or string[:6] == "finish"): 
            with open("path.txt", 'w') as file: pass
        self.print_file.write(string)
        self.print_file.flush() 
        #print('write', string)

    def write_map(self):
        with open("passability_map.txt", 'w') as file: pass
        map = g_field.game_field.get_map()
        map_file = open("passability_map.txt", "r+", encoding='utf-8')
        map_file.write(f"{g_field.game_field.field_size.y} {g_field.game_field.field_size.x}\n")
        for line in map:
            for el in line:
                map_file.write(f"{int(el)} ")
            map_file.write('\n')
        map_file.flush() 
        map_file.close()

file : File 

def request (command : str, **kwargs) -> list[Vector2Int] | None:
    global file
    if command == "start":
        file = File()
        process = subprocess.Popen(["./pathfinding"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return
    elif command == "new":
        #yyy = field.game_field.get_map()
        #for u in yyy:
        #    for xx in u:
        #        print(xx)
        file.write_map()
        file.write_command("new\n")
        return
    elif command == "path":
        s : Vector2Int = kwargs["start"]
        f : Vector2Int = kwargs["finish"]
        field_size : Vector2Int = g_field.game_field.field_size
        #if g_field.game_field.get_map()[f.x][f.y] == 0:
        #    return [-1]
        if s.x < 0 or s.y < 0 or f.x < 0 or f.y < 0:
            return [-1]
        if s.x > field_size.x or s.y > field_size.y or f.x > field_size.x or f.y > field_size.y:
            return [-1]
        file.write_command(f"path {str(s)} {str(f)}\n")
        return file.read_path()
    elif command == "finish":
        s : Vector2Int = kwargs["start"]
        field_size : Vector2Int = g_field.game_field.field_size
        #if g_field.game_field.get_map()[f.x][f.y] == 0:
        #    return [-1]
        if s.x < 0 or s.y < 0:
            return -1
        if s.x > field_size.x or s.y > field_size.y:
            return -1
        file.write_command(f"finish {str(s)}\n")
        return file.read_coordinate()
    elif command == "stop":
        file.write_command(f"stop\n")
        file.__del__()
        return
