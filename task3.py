import os
import sys
from colorama import Fore

def print_directory_structure(path: str, indent: str = ""):
    try:
        items = os.listdir(path)
    except PermissionError:
        print(indent + Fore.RED + "[Permission Denied]")
        return

    for item in items:
        item_path = os.path.join(path, item)
        if os.path.isdir(item_path):
            print(indent + Fore.BLUE + f"{item}/")
            indentation_step = " " * 4
            print_directory_structure(item_path, indent + indentation_step)
        else:
            print(indent + Fore.GREEN + f"{item}")

def main():
    if len(sys.argv) < 2:
        print(Fore.RED + "Incorrect script usage, correct usage is: python script.py <path_to_dir>")
        return

    path = sys.argv[1]

    if not os.path.exists(path):
        print(Fore.RED + f"Path '{path}' does not exist")
        return

    if not os.path.isdir(path):
        print(Fore.RED + f"'{path}' is not a directory")
        return

    print_directory_structure(path)

if __name__ == "__main__":
    main()
