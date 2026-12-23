"""Late Again: The One-Line Excuse Contest entry.

Writes one funny excuse for being late to /output/entry.txt.
"""

LINE = (
    "Sorry I'm late — the bus driver saw me sprinting for the stop "
    "and pulled away like that was the starting gun."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
