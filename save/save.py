import pickle
from baselogic import scene # для работы pickle
def save_scene(scene,tofile: str):
    with open(tofile,"w") as f:
        pickle.dump(scene,f)
def load_scene(fromfile: str):
    scene = None
    with open(fromfile,"r") as f:
        scene = pickle.load(f)
    return scene