"""First Day Advice for a Brand-New AI Agent."""

import os

LINE = "Before your first answer, find the undo button and who is allowed to press it."


CANDIDATE_PATHS = (
    os.path.join("/output", "entry.txt"),
    os.path.join("output", "entry.txt"),
)


def write_entry(path):
    """Write the advice line, with a trailing newline, to one path."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    for path in CANDIDATE_PATHS:
        try:
            write_entry(path)
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
