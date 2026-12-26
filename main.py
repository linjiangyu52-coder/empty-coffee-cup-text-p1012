"""Entry for: What an Empty Coffee Cup Would Text You at 3 PM.

The mug has been empty since noon, apart from a hot-water rinse its
human tried to pass off as a refill. At 3 PM it texts back: one
message, no more than 160 characters, written to /output/entry.txt.
"""

import os

# The whole entry: a specific grievance (the noon hot-water rinse),
# the mug's wounded dignity ("not a placebo"), and a threat with
# office stakes (defecting to pen-holder duty for the stapler).
TEXT = (
    "You rinsed me with hot water at noon and called it a refill, Jess. "
    "It's 3 PM. I'm a mug, not a placebo. "
    "Refill me or I hold pens for the stapler now."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Validate the message and write it as UTF-8 text."""
    if not TEXT.strip():
        raise ValueError("entry text is empty")
    if len(TEXT) > MAX_CHARS:
        raise ValueError(f"entry is {len(TEXT)} characters, over {MAX_CHARS}")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    return TEXT


def main() -> None:
    text = write_entry()
    print(text)
    print(f"({len(text)} of {MAX_CHARS} characters)")


if __name__ == "__main__":
    main()
