import os

LINE = "Deploy Summoned Demons (rollback arrived in a fake moustache, then paged us twice)"
MAX_CHARS = 140


def main() -> None:
    assert LINE and "\n" not in LINE and "\r" not in LINE, "entry must be exactly one line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit is {MAX_CHARS}"
    assert len(LINE.split("(", 1)[0].split()) == 3, "alert must be exactly three words before the parenthesis"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
