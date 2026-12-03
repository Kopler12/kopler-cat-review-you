"""One Line Only: Your Cat's Honest Review of You.

The joke: the cat writes a one-star review of its human like a
disappointed houseguest -- locked out of rooms it was born to open,
evicted from its warm laptop bed, blamed for the 3am zoomies --
then undercuts its own verdict with "would nap again", because
for all the complaints, the lap is still home.
"""

import os

ENTRY = (
    "You lock doors I was born to open, sit on my warm laptop, "
    "then act shocked at 3am zoomies. One star, would nap again."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
