"""Модуль обмена данными с C++ для расчёта пути"""
import time
#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import subprocess
#from field import demomain   <- ТЕСТОВОЕ ПОЛЕ, ЗАМЕНИТЬ НА ОСНОВНОЕ, КОГДА ПОЯВИТСЯ
from baselogic.math import Vector2Int
class File:
    '''Обменник между питоном и с++'''
    def __init__(self):
        '''конструктор'''
        with open("moving/command.txt", 'w', encoding='utf-8'):
            pass
        self.print_file = open("moving/command.txt", "a+", encoding='utf-8')

    def __del__(self):
        '''деструктор'''
        self.print_file.close()

    def read_coordinate(self) -> Vector2Int:
        '''чтение координаты из ответа плюсов

        Returns:
            Vector2Int: координата
        '''
        start = time.time()
        timeout = 0.03
        input_file = open("moving/path.txt", "r+", encoding='utf-8')

        line = input_file.readline()
        while line in {"", "\n"}:
            if time.time() - start > timeout:
                input_file.close()
                return -1
            line = input_file.readline()
        coordinates = list(map(int, line.split()))
        if coordinates[0] == -1:
            return -1
        vector = Vector2Int(coordinates[0], coordinates[1])
        input_file.close()
        return vector

    def read_path(self) -> list[Vector2Int]:
        '''чтение пути из ответа плюсов

        Returns:
            list[Vector2Int]: путь
        '''
        answer = []
        start = time.time()
        timeout = 0.03
        input_file = open("moving/path.txt", "r+", encoding='utf-8')
        line = input_file.readline()
        while line not in {"end\n", "end"}:
            if time.time() - start > timeout:
                input_file.close()
                return [-1]
            while line in {"", "\n"}:
                if time.time() - start > timeout:
                    input_file.close()
                    return [-1]
                line = input_file.readline()
            if line in {"end\n", "end"}:
                break
            coordinates = list(map(int, line.split()))
            if coordinates[0] == -1:
                return [-1]
            vector = Vector2Int(coordinates[0], coordinates[1])
            answer.append(vector)
            line = input_file.readline()
            start = time.time()
        input_file.close()
        return answer
        #print('read', string, '\n')

    def write_command(self, string):
        '''запись команды для плюсов

        Args:
            string (str): что записать
        '''
        if (string[:4] == "path" or string[:6] == "finish"):
            with open("moving/path.txt", 'w', encoding='utf-8'):
                pass
        self.print_file.write(string)
        self.print_file.flush()
        #print('write', string)

    def write_map(self, scene, reverse = True):
        '''запись карты проходимостей для плюсов; reverse - нужно ли "переворачивать" матричку'''
        with open("moving/passability_map.txt", 'w', encoding='utf-8'):
            pass
        pass_map = scene.objects.get_first_by_name("field").get_map()
        pass_map = [list(row) for row in zip(*pass_map)]
        with open("moving/passability_map.txt", "r+", encoding='utf-8') as map_file:
            field = scene.objects.get_first_by_name("field")
            map_file.write(f"{field.field_size.y} {field.field_size.x}\n")
            for line in pass_map:
                for el in line:
                    map_file.write(f"{int(el)} ")
                map_file.write('\n')
            map_file.flush()

file : File

def request (command : str, **kwargs) -> list[Vector2Int] | None:
    '''запросы к плюсам

    Args:
        command (str): комманда (см. документацию)

    Returns:
        list[Vector2Int] | None: ответ на запрос
    '''
    global file
    if command == "start":
        file = File()
        subprocess.Popen(["./moving/pathfinding"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return
    if command == "new":
        #yyy = field.game_field.get_map()
        #for u in yyy:
        #    for xx in u:
        #        print(xx)
        file.write_map(kwargs["scene"])
        file.write_command("new\n")
        return
    if command == "path":
        s : Vector2Int = kwargs["start"]
        f : Vector2Int = kwargs["finish"]
        field_size : Vector2Int = kwargs["field_size"]
        #if demomain.scene1.objects.get_first_by_name("field").get_map()[f.x][f.y] == 0:
        #    return [-1]
        if s.x < 0 or s.y < 0 or f.x < 0 or f.y < 0:
            return [-1]
        if s.x > field_size.x or s.y > field_size.y or f.x > field_size.x or f.y > field_size.y:
            return [-1]
        file.write_command(f"path {str(s)} {str(f)}\n")
        return file.read_path()
    if command == "finish":
        s : Vector2Int = kwargs["start"]
        field_size : Vector2Int = kwargs["field_size"]
        #if demomain.scene1.objects.get_first_by_name("field").get_map()[f.x][f.y] == 0:
        #    return [-1]
        if s.x < 0 or s.y < 0:
            return -1
        if s.x > field_size.x or s.y > field_size.y:
            return -1
        file.write_command(f"finish {str(s)}\n")
        return file.read_coordinate()
    if command == "stop":
        file.write_command("stop\n")
        del file
        return
