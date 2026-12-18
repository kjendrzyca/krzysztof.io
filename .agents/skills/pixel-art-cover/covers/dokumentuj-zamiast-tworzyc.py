# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow", "uharfbuzz", "freetype-py"]
# ///
"""Cover for "Dokumentuj zamiast tworzyć".

An open notebook with handwriting, a lit candle in a brass holder, a pencil.
Usage: uv run covers/dokumentuj-zamiast-tworzyc.py <banner.png> [<instagram.png>]
"""
import math
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pixelart import (  # noqa: E402
    CRIMSON, GLOW_RAMP, GOLD, TEAL, Spot, Sprite, background, blit, dither_pick, dust,
    hex2rgb, instagram, new_canvas, palette, save, shadow,
)

TITLE = ["Dokumentuj", "zamiast tworzyć"]  # Instagram title lines
FLOOR = 74


def notebook():
    """Open notebook seen from the front and above; pages dip into the gutter."""
    s = Sprite(52, 15)
    xl = lambda y: 1 + max(0, 4 - (y + 1) // 2)  # noqa: E731 - left edge widens toward the viewer
    xr = lambda y: 50 - (xl(y) - 1)  # noqa: E731
    # top edge with the gutter dip
    s.hline(0, xl(0), 22, "o")
    s.hline(0, 29, xr(0), "o")
    s.hline(1, 23, 24, "o")
    s.hline(1, 27, 28, "o")
    s.hline(2, 25, 26, "o")
    for y in range(1, 10):
        s.set(xl(y), y, "o")
        s.set(xr(y), y, "o")
        for x in range(xl(y) + 1, xr(y)):
            if (x, y) not in s.px:
                s.set(x, y, "P" if x <= 25 else "Q")
    for y in range(3, 10):
        s.set(25, y, "g")
        s.set(26, y, "g")
    # handwriting
    rnd = random.Random(3)
    for y in (3, 5, 7):
        for x0, x1 in ((xl(y) + 3, 22), (29, xr(y) - 3)):
            x = x0
            while x < x1:
                n = rnd.randint(2, 5)
                s.hline(y, x, min(x + n - 1, x1), "l")
                x += n + 1
    # page block and cover
    s.hline(10, 1, 50, "o")
    s.row(11, 0, 50, "p")
    s.hline(11, 25, 26, "g")
    s.hline(12, 1, 50, "o")
    s.row(13, 0, 50, "c")
    s.hline(14, 1, 50, "o")
    return s


def candle():
    s = Sprite(14, 28)
    flame = ["..r.", ".rf.", ".fFr", "rfFf", "rFFf", "rfFr", ".ff."]
    for y, line in enumerate(flame):
        for i, k in enumerate(line):
            if k != ".":
                s.set(5 + i, y, k)
    s.set(6, 7, "o")  # wick
    # wax body with a drip on the right
    s.hline(8, 4, 9, "o")
    for y in range(9, 22):
        s.set(4, y, "o")
        s.hline(y, 5, 7, "x")
        s.set(8, y, "y")
        s.set(9, y, "o")
    s.set(9, 9, "x"); s.set(9, 10, "x"); s.set(10, 9, "o"); s.set(10, 10, "o"); s.set(9, 11, "o")
    # brass holder
    s.row(22, 3, 6, "C")
    s.row(23, 4, 4, "c")
    s.row(24, 1, 10, "C")
    s.row(25, 1, 10, "c")
    s.row(26, 2, 8, "k")
    s.hline(27, 3, 10, "o")
    return s


def pencil():
    s = Sprite(21, 5)
    s.hline(0, 1, 17, "o")
    s.set(0, 1, "o"); s.hline(1, 1, 2, "e"); s.set(3, 1, "m"); s.hline(1, 4, 16, "C"); s.set(17, 1, "W"); s.set(18, 1, "o")
    s.set(0, 2, "o"); s.hline(2, 1, 2, "E"); s.set(3, 2, "M"); s.hline(2, 4, 16, "c"); s.hline(2, 17, 18, "W"); s.set(19, 2, "L")
    s.set(0, 3, "o"); s.hline(3, 1, 2, "E"); s.set(3, 3, "M"); s.hline(3, 4, 16, "k"); s.set(17, 3, "W"); s.set(18, 3, "o")
    s.hline(4, 1, 17, "o")
    return s


def flame_glow(img, cx, cy, r):
    """Warm glow around the flame; keeps whichever pixel is brighter."""
    for y in range(max(0, int(cy - r)), min(img.height, int(cy + r) + 1)):
        for x in range(max(0, int(cx - r)), min(img.width, int(cx + r) + 1)):
            d = math.hypot(x - cx, (y - cy) * 1.1)
            if d < r:
                c = dither_pick(GLOW_RAMP, (1 - d / r) ** 1.6 * (len(GLOW_RAMP) - 1), x, y)
                if sum(hex2rgb(c)) > sum(img.getpixel((x, y))):
                    img.putpixel((x, y), hex2rgb(c))


def main(out, ig_out=None):
    img = new_canvas()
    background(img, [Spot(90, FLOOR, halo_rx=62, halo_ry=30, halo_rise=18, pool_rx=60, pool_ry=10)])

    cx_, cy_ = 55, FLOOR - 27  # candle top-left
    flame_glow(img, cx_ + 6.5, cy_ + 3, 22)
    dust(img, [(90, FLOOR), (cx_ + 6, cy_ + 3)], count=80, seed=11)

    shadow(img, cx_ + 2, cx_ + 11, FLOOR)
    blit(img, candle(), cx_, cy_, palette(GOLD, {"x": "#e8d9b8", "y": "#b8a483",
                                                 "F": "#fff4cc", "f": "#f6c35a", "r": "#d9692a"}))
    shadow(img, 74, 123, FLOOR)
    blit(img, notebook(), 73, FLOOR - 14, palette(CRIMSON, {
        "P": "#e3cfa6", "Q": "#c9b38a", "g": "#8f7a5a", "l": "#6e5a4a", "p": "#a08a66"}))
    blit(img, pencil(), 98, FLOOR + 2, palette(TEAL, {
        "e": "#c4626a", "E": "#8e3a44", "m": "#a29eaa", "M": "#5c5866", "W": "#d8a46a", "L": "#2a2430"}))

    save(img, out)
    if ig_out:
        instagram(img, TITLE, ig_out, art_scale=8, rows=(18, 98))


if __name__ == "__main__":
    main(*sys.argv[1:3])
