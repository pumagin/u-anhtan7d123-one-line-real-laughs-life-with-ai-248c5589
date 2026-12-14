from pathlib import Path

LINE = "At 2:13 a.m. I asked my AI for a breakup text; it sent my ex 'you up?' instead—now we're back together and it wants credit."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
