import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from baselogic.math import Vector2, Vector2Int
from field import field
game_field : field.Field = field.Field("field", Vector2(0, 0), Vector2(1, 1), Vector2Int(3, 3),
                                    [[0, 1, 1], [0, 0, 1], [1, 1, 1]])