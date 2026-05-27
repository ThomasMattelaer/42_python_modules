import sys
from typing import IO


def ft_ancient_text() -> None:
    argc = len(sys.argv)
    print("=== Cyber Archives Recovery ===")
    if (argc != 2):
        print("Usage: ft_ancien_text.py <file>")
        return
    try:
        print(f"Accessing file '{sys.argv[1]}'")

        f: IO = open(sys.argv[1])
        print("---\n")
        print(f.read())
        print("---")
        f.close()
        print(f"File '{sys.argv[1]}' closed.")
    except (FileNotFoundError, PermissionError) as e:
        print(f"Error opening file '{sys.argv[1]}' : {e}")


if __name__ == "__main__":
    ft_ancient_text()
