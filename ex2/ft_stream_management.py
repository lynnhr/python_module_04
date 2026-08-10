import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    filename = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    try:
        file: typing.IO = open(filename, "r")
    except OSError as e:
        print(
            f"[STDERR] Error opening file '{filename}': {e}",
            file=sys.stderr,
        )
        return

    print("---")
    content = file.read()
    print(content, end="")
    print("---")
    file.close()
    print(f"File '{filename}' closed.")

    transformed = "".join(line + "#\n" for line in content.splitlines())

    print("Transform data:")
    print("---")
    print(transformed, end="")
    print("---")

    print("Enter new file name (or empty): ", end="")
    sys.stdout.flush()
    new_filename = sys.stdin.readline().rstrip("\n")
    if not new_filename:
        print("Not saving data.")
        return

    print(f"Saving data to '{new_filename}'")
    try:
        new_file: typing.IO = open(new_filename, "w")
    except OSError as e:
        print(
            f"[STDERR] Error opening file '{new_filename}': {e}",
            file=sys.stderr,
        )
        print("Data not saved")
        return

    new_file.write(transformed)
    new_file.close()
    print(f"Data saved in file '{new_filename}'.")


if __name__ == "__main__":
    main()
