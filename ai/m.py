import pyray
from raylib import colors
import random
import datetime
import time
import subprocess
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

file = File()

class O:
    def __init__(self):
        self.mood = ':)'
        self.x = random.randint(10, 700)
        self.y = random.randint(10, 500)
        self.a = random.randint(0, 6) / 10
        self.agg = 0
    def to_bad(self):
        self.mood = '>:('
    def draw(self):
        c = colors.GOLD
        if (self.mood == ':)'): c = colors.BLUE
        else: c = colors.RED
        pyray.draw_rectangle(self.x, self.y, 30, 30, c)
    def update(self, x):
        if (self.mood == '>:('): return
        file.write(f"agg {self.a} {x}\n")
        self.agg = file.read()
        while (self.agg == "" or self.agg == "\n"): self.agg = file.read()
    def check(self):
        if self.mood == '>:(' : return
        probability_per_frame = 1 - (1 - float(self.agg)) ** (1 / (60 * 180))
        if random.random() < probability_per_frame:
                self.to_bad()

def set_ver(x):
    file.write(f"add {x}\n")
    ad = file.read() 
    while (ad == "" or ad == "\n"): ad = file.read()
    return float(ad)
    

def add(l, Max, ad):
    probability_per_frame = 1 - (1 - ad) ** (1 / (60 * 5))
    if random.random() < probability_per_frame:
        l.append(O())
        for el in l:
            el.update(len(l)/Max)
        return set_ver(len(l)/Max)
    return ad

def main():
    l = []
    Max = 10
    l.append(O())
    ver = set_ver(len(l) / Max)
    pyray.init_window(800, 600, 'test')
    pyray.set_target_fps(60)
    l[0].update(len(l) / Max)
    #time.sleep(5)
    while not pyray.window_should_close():
        pyray.begin_drawing()
        pyray.clear_background(colors.GREEN)
        for el in l:
            el.draw()
            el.check()
        ver = add(l, Max, ver)
        pyray.draw_text(f"{datetime.datetime.now().time()}", 0, 10, 30, colors.BLACK)
        pyray.end_drawing()
    pyray.close_window()
if __name__ == '__main__':
    process = subprocess.Popen(["ai/coefficient"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    main()
    file.write(f"stop\n")
    file.__del__()