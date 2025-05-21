"""
1. Чистим то что уже есть
2. Создаем .html
3. Кидаем *.html в documentation/
"""
if __name__ == "__main__":
    import subprocess
    import sys
    if sys.platform.startswith('win'):
        subprocess.run(["cmd", "/c", "del", "/q", "documentation\\*"], shell=True)
        subprocess.run(["python", "-m", "pydoc", "-w", ".\\"])
        subprocess.run(["cmd", "/c", "move", "*.html", "documentation"], shell=True)
    else:
        subprocess.run(["rm", "-rf", "documentation/*"])
        subprocess.run(["python","-m","pydoc","-w","./"])
        subprocess.run(["mv", "*.html", "documentation"])