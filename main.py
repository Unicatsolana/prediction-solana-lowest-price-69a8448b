"""Write one predicted lowest SOL price for the next 24 hours.

Deterministic, standard library only: no clock, random, network,
subprocess, or dynamic evaluation. The output directory comes from
the OUTPUT_DIR environment variable (default /output) so local tests
can redirect it; the directory is created if missing and is never
deleted.
"""

import os

ENTRY_TEXT = (
    "SOL's 24h low is $55.87: $62.97 capped every bounce, $58.68 "
    "breaks, and stops below S2 $56.32 get hunted before buyers step in."
)

MAX_CHARS = 180


def validate(text: str) -> str:
    """Enforce the gate locally so a bad edit fails before writing."""
    assert text == text.strip(), "entry must not pad with whitespace"
    assert text, "entry must not be empty or only whitespace"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-180 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")  # raises if the text is not UTF-8 encodable
    return text


def main() -> None:
    text = validate(ENTRY_TEXT)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
