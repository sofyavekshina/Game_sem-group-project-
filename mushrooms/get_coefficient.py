"""Модуль обмена данными с C++ для расчёта коэффициентов"""
import subprocess
from baselogic.fps import FPSmanager
import time

def probability_per_frame(probability : float, seconds : float):
    '''Вероятность в одном кадре

    Args:
        probability (float): вероятность события за <seconds> секунд
        seconds (float): за сколько секунд дана <probability>

    Returns:
        float: вероятность за кадр
    '''
    return 1 - (1 - probability) ** (1 / (FPSmanager().get_fps() * seconds))

class File:
    '''Обменник между питоном и с++'''
    def __init__(self):
        '''конструктор'''
        with open("mushrooms/command.txt", 'w', encoding='utf-8'):
            pass
        with open("mushrooms/value.txt", 'w', encoding='utf-8'):
            pass
        self.print_file = open("mushrooms/command.txt", "a+", encoding='utf-8')
        self.input_file = open("mushrooms/value.txt", "r+", encoding='utf-8')

    def __del__(self):
        '''деструктор'''
        self.print_file.close()
        self.input_file.close()

    def read(self) -> str:
        '''чтение ответа плюсов

        Returns:
            str: ответ плюсов
        '''
        string = self.input_file.readline()
        #print('read', string, '\n')
        return string

    def write(self, string : str):
        '''запись для плюсов

        Args:
            string (str): что записать
        '''
        self.print_file.write(string)
        self.print_file.flush()
        #print('write', string)

file : File

def request (command : str, **kwargs) -> float | None:
    '''запросы к плюсам

    Args:
        command (str): комманда (см. документацию)

    Returns:
        float | None: ответ на запрос
    '''
    global file
    start = time.time()
    timeout = 0.03
    if command == "start":
        file = File()
        subprocess.Popen(["./mushrooms/coefficient"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return
    if command == "add":
        x = kwargs["x"]
        file.write(f"add {x}\n")  # x
        answer = file.read()
        while answer in {"", "\n"}:
            if time.time() - start > timeout:
                return 1
            answer = file.read()
        return float(answer)
    if command == "aggression":
        x = kwargs["x"]
        a = kwargs["a"]
        file.write(f"agg {a} {x}\n") # a  x
        answer = file.read()
        while answer in {"", "\n"}:
            if time.time() - start > timeout:
                return 1
            answer = file.read()
        return float(answer)
    if command == "stop":
        file.write("stop\n")
        del file
        return
