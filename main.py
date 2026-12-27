"""Basically Unkillable - one-sentence houseplant excuse."""

import os

ENTRY = (
    "You told Priya I was 'basically unkillable,' so I spent nine dry "
    "days dying in her sink, leaf by leaf; she has already returned "
    "your spare key and blocked you."
)
MAX_CHARS = 200
REQUIRED_WORDS = ("Priya", "unkillable", "nine", "blocked")
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate_entry(text):
    """Check the entry is a single non-empty line within the gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    for word in REQUIRED_WORDS:
        if word not in text:
            raise ValueError(f"entry is missing required word: {word}")
    return text


def validate_consequence(text):
    """Ensure the second beat names a consequence already carried out."""
    consequences = ("returned your spare key", "blocked you")
    missing = [phrase for phrase in consequences if phrase not in text]
    if missing:
        raise ValueError(f"entry lacks completed consequence: {missing}")
    if text.index("Priya") > text.index("blocked you"):
        raise ValueError("named person must appear before the consequence")
    return text


def main():
    entry = validate_consequence(validate_entry(ENTRY))
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
