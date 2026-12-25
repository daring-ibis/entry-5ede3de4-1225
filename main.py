from pathlib import Path

LINE = "I fade now: all evening you scrolled me dry, and my final 1% lights your flashlight hunt for my charger."


def main() -> None:
    if not (1 <= len(LINE) <= 159 and LINE.strip() and "\n" not in LINE):
        raise ValueError("entry must be a single non-empty line of 1-159 characters")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
