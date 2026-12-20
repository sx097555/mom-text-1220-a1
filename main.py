#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner entry.

Writes one text message a mom sends right after first learning to text
to /output/entry.txt. The line stacks three first-text tells: all caps,
a message meant for one kid that proves the other kid can reply fast,
and a letter-style sign-off.
"""

from pathlib import Path

ENTRY = (
    "HI SWEETIE, MOM HERE. I TEXTED YOUR BROTHER BY MISTAKE AND HE "
    "REPLIED IN 4 SECONDS, SO I KNOW IT'S POSSIBLE. LOVE, MOM"
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, over the 120 limit"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
