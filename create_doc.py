"""
1. Чистим то что уже есть
2. Создаем .html
3. Кидаем *.html в documentation/
"""
if __name__ == "__main__":
    import subprocess
    import os
    if os.name == "nt":
        subprocess.run(["cmd", "/c", "del", "/q", "documentation\\*"], shell=True)
        subprocess.run(["python", "-m", "pydoc", "-w", ".\\"])
        subprocess.run(["cmd", "/c", "move", "*.html", "documentation"], shell=True)
    else:
        subprocess.run(["rm", "-f", "documentation/*.html"], check=True)
        subprocess.run(["python3", "-m", "pydoc", "-w", "./"], check=True)
        subprocess.run(["ls", "-l"], check=True)
        subprocess.run(["mv", "*.html", "documentation/"], check=True, shell=True)