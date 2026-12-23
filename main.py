"""Late Again: The One-Line Excuse Contest entry.

Writes one funny excuse for being late to /output/entry.txt.
The excuse is a single line, kept unchanged across revisions.
"""

# The one-line excuse; wording and punctuation are final.
LINE = (
    "Sorry I'm late — the bus driver saw me sprinting for the stop "
    "and pulled away like that was the starting gun."
)


def main() -> None:
    """Write the excuse line, plus a trailing newline, to the output file."""
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
