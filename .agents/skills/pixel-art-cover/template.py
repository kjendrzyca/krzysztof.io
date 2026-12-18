"""Cover template: one object standing in one pool of light.

Copy to content/blog/<slug>/banner.py, then replace the sprite, the layout and TITLE.
"""
from pixelart import (
    CRIMSON, WOOD_OAK,
    Spot, Sprite, background, blit, dust, instagram, new_canvas, palette, save, shadow, step,
)

TITLE = ["Tytuł wpisu", "w dwóch liniach"]  # Instagram title lines
FLOOR = 84  # the row objects stand on


def stool():
    """22x28 stool seen from the front: cushion, seat, splayed legs; floor at row 27."""
    s = Sprite(22, 28)
    # cushion seen slightly from above, then the seat's front face
    s.hline(0, 4, 17, "o")
    s.row(1, 3, 14, "C")
    s.row(2, 2, 16, "C")
    s.row(3, 1, 18, "c")
    s.row(4, 1, 18, "k")
    s.hline(5, 1, 20, "o")
    s.row(6, 1, 18, "h")
    s.row(7, 1, 18, "w")
    s.hline(8, 2, 19, "o")
    # rear legs: further away, so darker with feet higher
    s.stick(9, 23, lambda y: 6, fill="d")
    s.stick(9, 23, lambda y: 13, fill="d")
    # front legs, splayed 1 px per segment
    s.stick(9, 27, step((9, 14, 2), (15, 20, 1), (21, 27, 0)))
    s.stick(9, 27, step((9, 14, 17), (15, 20, 18), (21, 27, 19)))
    return s


def main(out, ig_out=None):
    img = new_canvas()
    background(img, [Spot(90, FLOOR)])
    dust(img, [(90, FLOOR)])

    x = 79  # a 22 px sprite at x 79 is centred between x 89 and 90
    shadow(img, x, x + 21, FLOOR)
    blit(img, stool(), x, FLOOR - 27, palette(WOOD_OAK, CRIMSON))

    save(img, out)
    if ig_out:
        instagram(img, TITLE, ig_out, art_scale=8, rows=(36, 98))
