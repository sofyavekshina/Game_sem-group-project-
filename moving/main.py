from get import *
import pyray
from raylib import colors
import g_field

def main():
    #перед тем, как заустить main, убедитесь, что находитесь в консоли в директории moving
    request("new")
    first = request("path", start_x = 1, start_y = 0, finish_x = 0, finish_y = 2)
    for i in first:
        print(i[0], i[1])
    print()
    first = request("path", start_x = 2, start_y = 2, finish_x = 2, finish_y = 0)
    for i in first:
        print(i[0], i[1])
    print()
    g_field.game_field._passability_map = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
    request("new")
    first = request("path", start_x = 1, start_y = 0, finish_x = 0, finish_y = 2)
    for i in first:
        print(i[0], i[1])
if __name__ == '__main__':
    request("start")
    main()
    request("stop")