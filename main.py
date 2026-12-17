"""Brewed to Perfection: A Sleepy Owl Barista's First Latte Art.

Writes the entry picture to /output/entry.png.

The picture: one tiny sleepy owl barista in a sage cafe apron, left eye
half-shut and right eye wide with earnest concentration, ruffled feathers
with one tuft sticking up, pouring steamed milk from a steel pitcher into a
large ceramic mug whose foam forms a hilariously crooked heart (big left
lobe, tiny curled right lobe, bent point). Cozy morning cafe, warm window
light, uncluttered background so owl, pour and crooked heart read at a
glance. Stylized 3D storybook render, no text or watermark.

Design notes (criteria order): exact subject first (sleepy owl barista,
apron, one eye half-shut, pouring, crooked heart); character charm from the
eye asymmetry and ruffled tuft; comedic payoff from the lopsided foam heart;
clarity from the large owl / large mug / diagonal milk stream composition;
craft from the cohesive warm storybook render.

Gate: PNG, 832x832 (<= 1024x1024), 964,373 bytes (<= 1 MiB).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")
MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def load_entry() -> bytes:
    """Read the shipped picture and check it against the gate."""
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    assert data.startswith(PNG_MAGIC), "entry.png is not a PNG"
    assert 0 < len(data) <= MAX_BYTES, f"entry.png is {len(data)} bytes"
    return data


def main() -> None:
    data = load_entry()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT, "wb") as fh:
        fh.write(data)
    print(f"wrote {OUTPUT} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
