from pathlib import Path

LINE = "Dying at 1%, I shine once more — your flashlight, hunting for my charger."


def main() -> None:
    if not (1 <= len(LINE) <= 159 and LINE.strip() and "\n" not in LINE):
        raise ValueError("entry must be a single non-empty line of 1-159 characters")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
