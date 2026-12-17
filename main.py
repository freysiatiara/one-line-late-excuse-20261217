"""One-line excuse for being late to work.

Writes the single judged line to /output/entry.txt when that
directory is available, and prints the same line.
"""

LINE = (
    "Sorry I'm late — the toddler next door locked us in the stairwell "
    "and charged one story per floor to let us out."
)


def main() -> None:
    try:
        from pathlib import Path

        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
