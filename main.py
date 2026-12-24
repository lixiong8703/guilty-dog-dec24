"""Entry point: render the guilty-dog Christmas picture to /output/entry.png.

Stdlib only, deterministic: two runs produce byte-identical PNGs.
Falls back to ./entry.png when /output is not writable (local preview).
"""
import os

from canvas import Canvas
from scene import draw


def main():
    canvas = Canvas(1024, 1024)
    draw(canvas)
    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        size = canvas.save_png(out)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
        size = canvas.save_png(out)
    print(f"wrote {out} ({size} bytes, 1024x1024)")


if __name__ == "__main__":
    main()
