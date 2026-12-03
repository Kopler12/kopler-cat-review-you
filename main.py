"""One Line Only: Your Cat's Honest Review of You.

The joke: the cat writes a one-star review of its human like a
disappointed houseguest -- locked out, fed late, evicted from its
warm laptop bed, then blamed for the 3am zoomies -- and undercuts
its own verdict with "would nap again", because for all the
complaints, the lap is still home. The triple accusation
("lock me out, feed me late, steal my warm laptop") is the setup;
the twist is that the harshest critic in the house still wants
to stay.
"""

import os

ENTRY = (
    "You lock me out, feed me late, steal my warm laptop, "
    "then blame me for 3am zoomies. One star, would nap again."
)

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> str:
    """Check the entry against the competition gate and return it.

    The gate needs UTF-8 text of 1 to 120 characters, not only
    whitespace, written as exactly one line with no trailing
    newline. Fail loudly here instead of shipping a bad file.
    """
    text.encode("utf-8")  # raises UnicodeEncodeError on bad input
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.strip() != text or not text.strip():
        raise ValueError("entry must not be blank or padded with whitespace")
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> None:
    entry = validate_entry(ENTRY)
    write_entry(entry)
    print(f"{entry} ({len(entry)} chars)")


if __name__ == "__main__":
    main()
