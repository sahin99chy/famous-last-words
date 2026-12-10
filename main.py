"""Famous Last Words Before Prod Breaks — entry generator.

Writes the entry line to /output/entry.txt, byte-exact with no trailing
newline. The line is 57 characters, inside the bounty gate of 1-140
characters. The file is read back after writing and verified byte for
byte against the line before the line is printed.
"""

import os

LINE = "All 4,000 tests pass. I wrote all 4,000 tests. Deploying."


def verify_output(path, expected):
    """Read the entry file back and fail loudly unless it is byte-exact."""
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected.encode("utf-8"):
        raise SystemExit(
            "entry mismatch: %r is %d bytes, expected %d bytes for %r"
            % (path, len(actual), len(expected), expected)
        )


def main():
    assert 1 <= len(LINE) <= 140

    os.makedirs("/output", exist_ok=True)

    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

    # Read back and verify the file holds exactly the line, byte for byte.
    verify_output("/output/entry.txt", LINE)

    print(LINE)


if __name__ == "__main__":
    main()
