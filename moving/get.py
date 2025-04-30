from raylib import colors
import subprocess
import g_field

class File:
    def __init__(self):
        with open("command.txt", 'w') as file: pass
        self.print_file = open("command.txt", "a+", encoding='utf-8')
    
    def __del__(self):
        self.print_file.close()

    def read(self):
        answer = []
        input_file = open("path.txt", "r+", encoding='utf-8')
        line = input_file.readline()
        while line != "end\n" and line != "end": 
            while line == "" or line == "\n": line = input_file.readline()
            answer.append(list(map(int, line.split())))
            line = input_file.readline()
        input_file.close()
        return answer
        #print('read', string, '\n')
    
        
    def write_command(self, string):
        self.print_file.write(string)
        self.print_file.flush() 
        #print('write', string)
        if (string[:4] == "path"): 
            with open("path.txt", 'w') as file: pass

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

def request (command : str, **kwargs) -> float | None:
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
        s_x = kwargs["start_x"]
        s_y = kwargs["start_y"]
        f_x = kwargs["finish_x"]
        f_y = kwargs["finish_y"]
        file.write_command(f"path {s_x} {s_y} {f_x} {f_y}\n")
        return file.read()
    elif command == "stop":
        file.write_command(f"stop\n")
        file.__del__()
        return
