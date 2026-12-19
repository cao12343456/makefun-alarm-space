"""Write the funniest excuse entry to /output/entry.txt."""

import os

ENTRY = "My alarm clock and I are in a committed relationship, but this morning it decided we needed space."


def output_dir():
    # Grader writes to /output; local runs fall back to ./output.
    """Prefer the grader's /output, fall back to a local output/ folder."""
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
