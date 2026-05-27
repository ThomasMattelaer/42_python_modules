import sys
from typing import IO


def ft_stream_management() -> None:
    argc = len(sys.argv)
    print("=== Cyber Archives Recovery & Preservation ===")
    if (argc != 2):
        print("Usage: ft_ancien_text.py <file>", file=sys.stderr)
        return
    try:
        print(f"Accessing file '{sys.argv[1]}'\n---\n")
        f: IO = open(sys.argv[1])
        content = f.read()
        print("---\n")
        print(content)
        print("---")
        f.close()
        print(f"File '{sys.argv[1]}' closed.")
        lines = content.rstrip("\n").split("\n")
        lines = [line + "#" for line in lines]
        content = '\n'.join(lines)
        print("Transform data:\n---\n")
        print(content)
        print("\n---")
        print("Enter the new file name (or empty): ", end="", flush=True)
        name = sys.stdin.readline().rstrip("\n")
        if (name == ""):
            print("Not saving data.")
            return
        print(f"Saving data to {name}")
        f2: IO = open(name, "w")
        f2.write(content)
        f2.close()
        print(f"Data saved in file {name}")
    except (FileNotFoundError, PermissionError, OSError) as e:
        print(f"[STDERR] Error opening file '{sys.argv[1]}' : {e}",
              file=sys.stderr)


if __name__ == "__main__":
    ft_stream_management()
