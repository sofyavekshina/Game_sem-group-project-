import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from baselogic.math import Vector2, Vector2Int
from get import *
import pyray
from raylib import colors
import g_field

def main():
    #перед тем, как заустить main, убедитесь, что находитесь в консоли в директории moving
    request("new")
    print()
    first = request("finish", start = Vector2Int(-1, 0))
    print(str(first)) # -1
    print()
    first = request("finish", start = Vector2Int(1, 0))
    print(str(first)) # (2, 0) ∨ (2, 1) ∨ (2, 2) ∨ (1, 2) ∨ (0, 2)
    print()
    first = request("finish", start = Vector2Int(100, 0))
    print(str(first)) # -1
    print()    
    first = request("path", start = Vector2Int(1, 0), finish = Vector2Int(0, 2))
    for i in first:
        print(str(i)) 
        """
        1 0
        2 0
        2 1
        2 2
        1 2
        0 2
        """
    print()
    first = request("path", start = Vector2Int(2, 2), finish = Vector2Int(2, 0))
    for i in first:
        print(str(i))
        """
        2 2
        2 1
        2 0
        """
    print()
    g_field.game_field._passability_map = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
    request("new")
    first = request("path", start = Vector2Int(1, 0), finish = Vector2Int(0, 2))
    for i in first:
        print(str(i))
        """
        1 0
        0 1
        0 2
        """
    print()
    g_field.game_field._passability_map = [[1, 1, 1], [0, 0, 0], [1, 1, 1]] 
    request("new")
    first = request("path", start = Vector2Int(1, 1), finish = Vector2Int(0, 2))
    for i in first:
        print(str(i)) # -1
    print()
    first = request("path", start = Vector2Int(1, 0), finish = Vector2Int(0, 2))
    for i in first:
        print(str(i)) # -1
    print()
    first = request("path", start = Vector2Int(-1, 0), finish = Vector2Int(0, 2))
    for i in first:
        print(str(i)) # -1
    print()
    first = request("path", start = Vector2Int(100, 0), finish = Vector2Int(0, 2))
    for i in first:
        print(str(i)) # -1
    print()
    g_field.game_field._passability_map = [[1, 0, 1], [0, 0, 1], [1, 1, 1]] 
    request("new")
    first = request("finish", start = Vector2Int(0, 0))
    print(str(first)) # -1
    print()
if __name__ == '__main__':
    request("start")
    main()
    request("stop")