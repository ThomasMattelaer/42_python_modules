def secure_archive(file_name: str, action: int | str = 1,
                   content: str = "") -> tuple[bool, str]:
    print("=== Cyber Archives Security ===")
    try:
        if action == 1 or action == "read":
            with open(file_name) as f:
                print("Using 'secure_archive' to read from a regular file")
                tup = (True, f.read())
                print(tup)
                return tup
        elif action == 2 or action == "write":
            with open(file_name, "w") as f:
                print("Using 'secure_archive' to write previous content to a "
                      + "new file")
                f.write(content)
                tup = (True, "Content successfully written to file")
                print(tup)
                return tup
        else:
            return (False, "Test")
    except OSError as e:
        print("Using 'secure_archive' to read from an nonexistent file:")
        tup = (False, str(e))
        print(tup)
        return tup


if __name__ == "__main__":
    secure_archive("tes2", 1, "test")
