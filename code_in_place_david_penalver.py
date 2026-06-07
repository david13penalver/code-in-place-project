import os
import sys

def list_directory(path="."):
    try:
        entries = os.listdir(path)
        for entry in entries:
            print(entry)
    except FileNotFoundError:
        print(f"ls: cannot access '{path}': No such file or directory")
    except NotADirectoryError:
        print(path)

def main():
    if len(sys.argv) > 1:
        for arg in sys.argv[1:]:
            list_directory(arg)
    else:
        list_directory()

if __name__ == "__main__":
    main()
