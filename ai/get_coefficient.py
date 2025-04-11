import pyray
from raylib import colors
import random
import datetime
import time
import subprocess

FPS = 60

def probability_per_frame(probability, seconds):
    return 1 - (1 - probability) ** (1 / (FPS * seconds))

class File:
    def __init__(self):
        with open("test_command.txt", 'w') as file: pass
        with open("test_value.txt", 'w') as file: pass
        self.print_file = open("test_command.txt", "a+", encoding='utf-8')
        self.input_file = open("test_value.txt", "r+", encoding='utf-8')
    
    def __del__(self):
        self.print_file.close()
        self.input_file.close()

    def read(self):
        string = self.input_file.readline()
        #print('read', string, '\n')
        return string
        
    def write(self, string):
        self.print_file.write(string)
        self.print_file.flush() 
        #print('write', string)

file : File 

def request (command : str, **kwargs) -> float | None:
    global file
    if command == "start":
        file = File()
        process = subprocess.Popen(["./coefficient"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return
    elif command == "add":
        x = kwargs["x"]
        file.write(f"add {x}\n")  # x
        answer = file.read() 
        while answer == "" or answer == "\n": answer = file.read()
        return float(answer)
    elif command == "aggression":
        x = kwargs["x"]
        a = kwargs["a"]
        file.write(f"agg {a} {x}\n") # a  x
        answer = file.read()
        while answer == "" or answer == "\n": answer = file.read()
        return float(answer)
    elif command == "stop":
        file.write(f"stop\n")
        file.__del__()
        return
