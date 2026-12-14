"""Left Behind by Me — a one-line excuse for oversleeping.

Writes the entry line to entry.txt inside the directory named by the
MAKEFUN_OUTPUT_DIR environment variable, falling back to /output when
that variable is not set. The output directory is created if needed and
the file is made world-readable so a grader running as another user can
read it.
"""

import os
import stat

ENTRY_LINE = "My alarm woke my dream self, who got ready and commuted without me."


def output_directory():
    """Return the directory the entry file should be written into."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    """Write the entry line to entry.txt in the output directory."""
    directory = output_directory()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
