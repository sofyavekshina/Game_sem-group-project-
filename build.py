"""Сборка приложения"""

import shutil
import subprocess
import sys
import os

def compile_cpp(source: str, output: str) -> None:
    """Компилирует C++ файл"""
    #print(f"Try: {source} to {output}")
    result = subprocess.run(
        ["g++", source, "-o", output],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    if result.returncode != 0:
        #print(f"Error {source}:\n{result.stderr}")
        sys.exit(1)
    else:
        #print(f"OK: {output}")
        pass


def main() -> None:
    """Главная функция"""

    file = sys.argv[1]
    name = sys.argv[2]
    include = [
        ("mushrooms/coefficient.exe", "mushrooms"),
        ("moving/pathfinding.exe", "moving"),
        ("textures", "textures"),
        ("assets", "assets"),
    ]
    compile_cpp("mushrooms/coefficient.cpp", "mushrooms/coefficient.exe")
    compile_cpp("moving/pathfinding.cpp", "moving/pathfinding.exe")
    include_command = []
    for dir in include:
        include_command.append("--add-data")
        include_command.append(f"{dir[0]}:{dir[1]}")

    command = [
        "pyinstaller",
        file,
        "--hide-console",
        "hide-early",
        "--noconfirm",
        "--clean",
        "--name",
        name,
        "--distpath",
        "build",
        "--workpath",
        "buildcache",
        "--contents-directory",
        ".",
    ]
    command += include_command

    subprocess.run(command)

    os.remove(f"{name}.spec")
    shutil.rmtree("buildcache")


if __name__ == "__main__":
    main()
