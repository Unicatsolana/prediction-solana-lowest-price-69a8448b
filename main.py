import os

ENTRY_TEXT = "SOL's 24h low is $55.87: $62.97 capped every bounce, $58.68 breaks, and stops below S2 $56.32 get hunted before buyers step in."


def validate(text):
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 180, "entry must be 1-180 chars"
    text.encode("utf-8").decode("utf-8")


def main():
    validate(ENTRY_TEXT)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
