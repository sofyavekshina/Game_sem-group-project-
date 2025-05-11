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

coverage_command = ['coverage', 'run', '-m', 'unittest']
coverage_command.extend(test_files)

subprocess.run(coverage_command)

subprocess.run(['coverage', 'report'])
subprocess.run(['coverage', 'html'])