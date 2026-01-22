import os

def scan_files(path, depth=0):
    try:
        files = os.listdir(path)
        if depth < 3:
            for file in files:
                file_path = os.path.join(path, file)
                if os.path.isdir(file_path):
                    scan_files(file_path, depth + 1)
    except FileNotFoundError:
        raise
    except RecursionError:
        print("Recursion limit reached")

try:
    scan_files("nonexistent", 1)
except FileNotFoundError:
    print("Path not found")