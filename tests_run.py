import os
import subprocess

def find_test_files(directory):
    test_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.py'):
                test_files.append(os.path.join(root, file))
    return test_files

directory_path = 'tests'
test_files = find_test_files(directory_path)

test_files.remove(r'tests\tests09_ui\tests_continue_menu.py')
test_files.remove(r'tests\tests09_ui\tests_settings_menu.py')

# Запускаем основную группу тестов
subprocess.run(['coverage', 'run', '-m', 'unittest'] + test_files)

special_test_files = [
    r'tests\tests09_ui\tests_continue_menu.py',
    r'tests\tests09_ui\tests_settings_menu.py'
]
subprocess.run(['coverage', 'run', '--append', '-m', 'unittest'] + special_test_files)
