"""Cover for "Zamień to w coś swojego".

Someone else's painting in a gold frame on the wall; in front of it an easel whose canvas shows
the same hills and sun painted the painter's own way (mirrored, teal instead of crimson);
a palette leans against the easel.
"""
import math

from pixelart import (
    CRIMSON, GOLD, MUTED, TEAL, WOOD_OAK,
    Spot, Sprite, background, blit, dust, instagram, new_canvas, palette, save, shadow,
)

TITLE = ["Zamień to", "w coś swojego"]  # Instagram title lines
FLOOR = 93

ORIGINAL = {"su": "#6b3a2a", "sl": "#a8603a", "sun": "#d8403f", "sh": "#f07a5a",
            "hb": "#5a1f2a", "hf": "#3a141c"}
OWN = {"su": "#163640", "sl": "#2b6b74", "sun": "#cfeee2", "sh": "#f4fff8",
       "hb": "#1d5058", "hf": "#0f2a33"}


def landscape(s, x0, y0, w, h, mirror=False):
    """Sky, a setting sun and two rows of hills inside (x0, y0, w, h). Keys: su sl sun sh hb hf.

    Shapes scale with the area, so the same motif reads the same at any size; mirror flips it.
    """
    def put(x, y, k):
        s.set(x0 + (w - 1 - x if mirror else x), y0 + y, k)

    split = int(h * 0.32)
    for y in range(h):
        for x in range(w):
            k = "su" if y < split else "sl"
            put(x, y, k)
    cx, cy, r = w * 0.7, h * 0.42, max(3, round(h * 0.2))
    for y in range(h):
        for x in range(w):
            if (x + 0.5 - cx) ** 2 + (y + 0.5 - cy) ** 2 <= r * r:
                hl = (x + 0.5 - cx + r * 0.35) ** 2 + (y + 0.5 - cy + r * 0.35) ** 2 <= (r * 0.4) ** 2
                put(x, y, "sh" if hl else "sun")
    for x in range(w):
        u = (x + 0.5) / w
        back = round(h * (0.56 - 0.09 * math.sin(u * math.tau * 1.1 + 0.6)))
        front = round(h * (0.78 - 0.07 * math.sin(u * math.tau * 0.7 + 2.4)))
        for y in range(back, h):
            put(x, y, "hb")
        for y in range(front, h):
            put(x, y, "hf")


def line(s, x0, y0, x1, y1, k):
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx + dy
    while True:
        s.set(x0, y0, k)
        if (x0, y0) == (x1, y1):
            return
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def framed_painting():
    """28x30: a gold frame (rows 8-29) hanging on a wire from a nail (row 0)."""
    s = Sprite(28, 30)
    line(s, 13, 1, 5, 8, "wire")
    line(s, 14, 1, 22, 8, "wire")
    s.set(13, 0, "o")
    s.set(14, 0, "o")
    top = 8
    w, h = 28, 22
    for y in range(h):
        for x in range(w):
            edge = x in (0, w - 1) or y in (0, h - 1)
            inner = x in (3, w - 4) and 3 <= y <= h - 4 or y in (3, h - 4) and 3 <= x <= w - 4
            if edge or inner:
                k = "o"
            elif y in (1, 2) or x in (1, 2):
                k = "C" if (y == 1 or x == 1) else "c"
            else:
                k = "k" if (y == h - 2 or x == w - 2) else "c"
            if 4 <= x <= w - 5 and 4 <= y <= h - 5:
                continue
            s.set(x, top + y, k)
    landscape(s, 4, top + 4, w - 8, h - 8)
    return s


def easel():
    """46x75 A-frame easel holding a canvas; floor at row 74."""
    s = Sprite(46, 75)
    # back leg, behind everything
    s.stick(4, 70, lambda y: 21, fill="d")
    # front legs, splayed
    s.stick(0, 74, lambda y: round(17 - 15 * y / 74))
    s.stick(0, 74, lambda y: round(26 + 15 * y / 74))
    s.hline(0, 18, 27, "o")
    # lower brace
    lo, hi = round(17 - 15 * 62 / 74) + 3, round(26 + 15 * 62 / 74) - 1
    s.hline(61, lo, hi, "o")
    s.hline(62, lo, hi, "d")
    s.hline(63, lo, hi, "o")
    # canvas: outline, a 1px unpainted edge, the painting
    cx0, cy0, cw, ch = 5, 17, 36, 29
    for y in range(cy0, cy0 + ch):
        for x in range(cx0, cx0 + cw):
            edge = x in (cx0, cx0 + cw - 1) or y in (cy0, cy0 + ch - 1)
            s.set(x, y, "o" if edge else "P")
    landscape(s, cx0 + 2, cy0 + 2, cw - 4, ch - 4, mirror=True)
    # top clamp
    s.hline(14, 18, 27, "o")
    s.hline(15, 17, 28, "h")
    s.hline(16, 17, 28, "w")
    s.set(16, 15, "o"); s.set(29, 15, "o"); s.set(16, 16, "o"); s.set(29, 16, "o")
    # ledge the canvas stands on
    s.hline(46, 2, 43, "o")
    s.row(47, 1, 42, "h")
    s.row(48, 1, 42, "w")
    s.row(49, 1, 42, "d")
    s.hline(50, 2, 43, "o")
    return s


def paint_palette():
    """18x12 artist's palette standing on its edge: a bite on the right, a thumb hole, paint dabs."""
    w, h = 18, 12

    def inside(x, y):
        in_body = ((x + 0.5 - 9) / 9) ** 2 + ((y + 0.5 - 6) / 6) ** 2 <= 1
        in_bite = (x + 0.5 - 18.5) ** 2 + (y + 0.5 - 6.5) ** 2 <= 3.2 ** 2
        in_hole = x in (12, 13) and y in (5, 6)
        return in_body and not in_bite and not in_hole

    s = Sprite(w, h)
    for y in range(h):
        for x in range(w):
            if not inside(x, y):
                continue
            border = any(not inside(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            s.set(x, y, "o" if border else ("h" if y <= 2 else ("d" if y >= 9 else "w")))
    for (x, y), (lit, base) in {(3, 4): ("r", "R"), (6, 2): ("g", "G"), (9, 2): ("t", "T"),
                                (4, 7): ("b", "b")}.items():
        s.set(x, y, lit); s.set(x + 1, y, lit); s.set(x, y + 1, base); s.set(x + 1, y + 1, base)
    return s


def main(out, ig_out=None):
    spot = Spot(90, FLOOR, halo_rx=72, halo_ry=44, halo_rise=36, pool_rx=56, pool_ry=9)
    img = new_canvas()
    background(img, [spot])
    dust(img, [(90, FLOOR), (56, 45)], count=80, seed=5)

    fx, fy = 43, 26  # frame sprite: nail at (fx+13, fy)
    blit(img, framed_painting(), fx, fy, palette(GOLD, {"wire": MUTED[1]}, ORIGINAL))

    ex, ey = 91, FLOOR - 74
    shadow(img, ex + 1, ex + 44, FLOOR)
    blit(img, easel(), ex, ey, palette(WOOD_OAK, OWN, {"P": "#e3cfa6"}))

    shadow(img, 79, 94, FLOOR)
    blit(img, paint_palette(), 77, FLOOR - 11, palette(WOOD_OAK, {
        "r": CRIMSON["C"], "R": CRIMSON["c"], "g": GOLD["C"], "G": GOLD["c"],
        "t": TEAL["C"], "T": TEAL["c"], "b": "#e3cfa6"}))

    save(img, out)
    if ig_out:
        instagram(img, TITLE, ig_out, rows=(4, 110))
