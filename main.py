"""Entry: funniest excuse for oversleeping, 120 characters max.

The joke: oversleeping reframed as a work meeting nobody
would let the speaker leave — relatable to anyone with a calendar.
"""
import os

TEXT = (
    "I didn't oversleep; I was stuck in a dream meeting "
    "and nobody would let me leave."
)


def main():
    # The bounty caps the line at 120 characters; stay well under.
    assert "\n" not in TEXT and len(TEXT) <= 120, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
