# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow", "uharfbuzz", "freetype-py"]
# ///
"""Cover for "Jak rozmawiam o doświadczeniach".

Two Scandinavian chairs facing each other, a thin arrow, the same chairs side by side.
Usage: uv run covers/jak-rozmawiam-o-doswiadczeniach.py <banner.png> [<instagram.png>]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pixelart import (  # noqa: E402
    CRIMSON, GOLD, MUTED, WOOD_DARK, WOOD_OAK,
    Spot, Sprite, background, blit, dust, instagram, new_canvas, palette, save, shadow, step,
)

TITLE = ["Jak rozmawiam", "o doświadczeniach"]  # Instagram title lines
TOP, BOT = 10, 74  # top edge of each chair row; chairs are 36 px tall


def chair_profile():
    """Side view, front of the seat to the right."""
    s = Sprite(22, 36)
    # legs, splayed
    s.stick(24, 35, step((24, 27, 4), (28, 31, 3), (32, 35, 2)))
    s.stick(24, 35, step((24, 27, 16), (28, 31, 17), (32, 35, 18)))
    s.hline(30, 6, 16, "o")  # stretcher
    # back post, leaning back
    s.stick(7, 17, step((7, 11, 2), (12, 17, 3)), foot=False)
    # crest rail
    s.hline(0, 2, 3, "o")
    for y in range(1, 7):
        s.row(y, 1, 2, "w")
        s.set(2, y, "h")
    s.hline(7, 1, 2, "o")
    # seat: cushion + apron
    s.hline(17, 4, 18, "o")
    s.row(18, 3, 15, "C")
    s.row(19, 3, 15, "c")
    s.row(20, 3, 15, "c")
    s.hline(21, 3, 19, "o")
    s.row(22, 3, 15, "w")
    s.hline(23, 4, 18, "o")
    return s


def chair_front():
    """The same chair seen from the front."""
    s = Sprite(22, 36)
    # rear legs: further away, so darker with feet higher
    s.stick(24, 32, lambda y: 6, fill="d")
    s.stick(24, 32, lambda y: 13, fill="d")
    # back posts and spindles
    s.stick(4, 15, lambda y: 3, foot=False)
    s.stick(4, 15, lambda y: 16, foot=False)
    for y in range(5, 15):
        s.set(8, y, "o")
        s.set(13, y, "o")
    # crest rail
    s.hline(0, 3, 18, "o")
    s.row(1, 2, 16, "h")
    s.row(2, 2, 16, "w")
    s.row(3, 2, 16, "d")
    s.hline(4, 3, 18, "o")
    # seat seen slightly from above, then its front face
    s.hline(15, 4, 17, "o")
    s.row(16, 3, 14, "C")
    s.row(17, 2, 16, "C")
    s.row(18, 1, 18, "c")
    s.row(19, 1, 18, "c")
    s.row(20, 1, 18, "k")
    s.hline(21, 1, 20, "o")
    s.row(22, 1, 18, "w")
    s.hline(23, 2, 19, "o")
    # front legs, splayed
    s.stick(24, 35, step((24, 27, 2), (28, 31, 1), (32, 35, 0)))
    s.stick(24, 35, step((24, 27, 17), (28, 31, 18), (32, 35, 19)))
    return s


def arrow():
    """Thin arrow, 2 px lines, centred on x 89-90; the shaft fades in at the top."""
    s = Sprite(180, 12)
    for y in range(12):
        k = ("m0", "m1")[y] if y < 2 else "m2"
        s.set(89, y, k)
        s.set(90, y, k)
    for k, y in enumerate(range(8, 12)):
        for x in (85 + k, 86 + k, 93 - k, 94 - k):
            s.set(x, y, "m2")
    return s


def main(out, ig_out=None):
    pa = palette(WOOD_OAK, CRIMSON)
    pb = palette(WOOD_DARK, GOLD)
    spots = [Spot(90, TOP + 35), Spot(90, BOT + 35)]

    img = new_canvas()
    background(img, spots)
    dust(img, [(s.cx, s.floor_y) for s in spots] + [(90, 60)])

    prof, front = chair_profile(), chair_front()

    # facing each other
    ax, bx = 62, 96
    shadow(img, ax + 2, ax + 20, TOP + 35)
    shadow(img, bx + 1, bx + 19, TOP + 35)
    blit(img, prof, ax, TOP, pa)
    blit(img, prof.mirrored(), bx, TOP, pb)

    blit(img, arrow(), 0, 56, {"m0": MUTED[0], "m1": MUTED[1], "m2": MUTED[2]})

    # side by side
    ax, bx = 66, 92
    shadow(img, ax, ax + 21, BOT + 35)
    shadow(img, bx, bx + 21, BOT + 35)
    blit(img, front, ax, BOT, pa)
    blit(img, front, bx, BOT, pb)

    save(img, out)
    if ig_out:
        instagram(img, TITLE, ig_out)


if __name__ == "__main__":
    main(*sys.argv[1:3])
