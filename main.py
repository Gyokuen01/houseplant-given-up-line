"""One line from a houseplant that has given up.

Writes the entry line to /output/entry.txt as UTF-8, one line,
well inside the 1-160 character gate. Deterministic, no network.
"""

import os

LINE = (
    "Don't bother watering me now. "
    "You came home from vacation and watered the fake one."
)


def output_path() -> str:
    """Return where the entry text belongs.

    The grader mounts /output; MAKEFUN_OUTPUT_DIR lets the same
    program be tested locally without touching the real mount.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
