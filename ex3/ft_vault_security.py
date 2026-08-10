def secure_archive(filename, action="read", content=""):
    try:
        if action in ("read", 0):
            with open(filename, "r") as file:
                data = file.read()
            return (True, data)
        else:
            with open(filename, "w") as file:
                file.write(content)
            return (True, "Content successfully written to file")
    except OSError as e:
        return (False, str(e))


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print()

    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/shadow"))
    print()

    print("Using 'secure_archive' to read from a regular file:")
    success, content = secure_archive("ancient_fragment.txt")
    print((success, content))
    print()

    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("ancient_fragment_copy.txt", "write", content))
    print()


if __name__ == "__main__":
    main()
