"""Your Mom's Most Repeated Line.

One line: the sentence your mom has repeated ten thousand times, word
for word the way she says it — specific enough that your whole family
hears her voice.
"""

import os

LINE = (
    "You're not leaving this table until you finish your rice — I don't "
    "care that you're twenty-eight, in this house the rice finishes when I "
    "say it finishes."
)


def build_line() -> str:
    """Return the line, checking it fits the gate (1-200 chars)."""
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line must be 1-200 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_line()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
