from pathlib import Path

LINE = (
    "Miso, a grey tabby with one torn ear, sleeps on my pillow, "
    "wakes me at 4:12 by sitting on my face, and has legally "
    "replaced me as the apartment's tenant."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only white space")


def main() -> None:
    validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
