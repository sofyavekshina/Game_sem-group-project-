"""Сборка приложения"""

import shutil
import subprocess
import sys
import os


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
