"""Cover for "Skup się na procesie, a nie na wynikach".

A glowing bar of iron on an anvil, mid-forging: sparks in the air, the hammer resting on the anvil.
"""
import math
import random

from pixelart import (
    GLOW_RAMP, WOOD_OAK, Spot, Sprite, background, blit, dither_pick, dust, hex2rgb, instagram,
    new_canvas, palette, save, shadow,
)

TITLE = ["Skup się na procesie,", "a nie na wynikach"]  # Instagram title lines
FLOOR = 88  # the row objects stand on

BARK = {"B": "#7a5236", "b": "#5a3a28", "c": "#36231c"}
IRON = {"h": "#9a92a6", "w": "#575164", "d": "#34303e", "g": "#d9925e"}  # g: face lit by the bar
HOT = {"Y": "#fff3c4", "y": "#ffd166", "a": "#f59a3b", "r": "#d4552b", "R": "#8e2a1f", "x": "#4a1a1c"}
HEAT = ["Y", "y", "a", "r", "R"]  # hottest -> coolest
SPARK = ["#fff3c4", "#ffd166", "#f59a3b"]


def outlined(w, h, fills, edge="o"):
    """Sprite from a {(x, y): key} fill map, with the outline drawn around the filled area."""
    s = Sprite(w, h)
    for (x, y), k in fills.items():
        s.set(x, y, k)
    for x, y in fills:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) not in fills:
                s.set(x + dx, y + dy, edge)
    return s


def anvil():
    """58x24 anvil, horn to the left; the base is centred on x 36, bottom outline on row 23."""
    fills = {}
    for y in range(1, 6):  # face
        for x in range(18, 55):
            fills[(x, y)] = ("g" if 19 <= x <= 42 else "h") if y == 1 else ("d" if y == 5 else "w")
    for x in range(2, 30):  # horn: a point whose underside curves down into the waist
        top, bottom = (2 if x < 5 else 1), 2 + round(8 * ((x - 2) / 27) ** 1.8)
        for y in range(top, max(bottom, 5) + 1 if x >= 18 else bottom + 1):
            if (x, y) not in fills:
                fills[(x, y)] = "h" if y == top else ("d" if y == bottom else "w")
    for y in range(6, 15):  # waist
        hw = 9 - round(3 * math.sin(math.pi * (y - 5) / 10))
        for x in range(36 - hw, 37 + hw):
            fills[(x, y)] = "d" if x >= 35 + hw else "w"
    for y in range(15, 23):  # base, with feet
        hw = 9 + round((y - 15) * 5 / 7)
        for x in range(36 - hw, 37 + hw):
            if (y == 21 and abs(x - 36) <= 3) or (y == 22 and abs(x - 36) <= 5):  # arch between the feet
                continue
            fills[(x, y)] = "d" if (x >= 35 + hw or y == 22) else ("h" if y == 15 else "w")
    return outlined(58, 24, fills)


def hot_bar():
    """24x5 bar fresh from the fire: white-hot at the left, cooling to dark red at the right."""
    fills = {}
    for x in range(1, 23):
        i = 0 if 5 <= x <= 12 else (1 if x <= 15 else (2 if x <= 18 else (3 if x <= 20 else 4)))
        for y, shift in ((1, 0), (2, -1), (3, 1)):  # brighter core, cooler underside
            fills[(x, y)] = HEAT[max(0, min(4, i + shift))]
    return outlined(24, 5, fills, edge="x")


def hammer():
    """32x7 hammer lying on its side: head at the left, handle to the right; it rests on row 6."""
    fills = {}
    for y in range(1, 6):
        for x in range(1, 9):
            fills[(x, y)] = "h" if y == 1 else ("d" if y == 5 or x == 8 else "w")
    for x in range(9, 31):
        fills[(x, 3)] = "H"
        fills[(x, 4)] = "W"
    return outlined(32, 7, fills)


def stump():
    """44x18 tree stump the anvil stands on: a cut face with rings, bark, roots; floor at row 17."""
    fills = {}
    rnd = random.Random(4)
    cracks = {}  # bark cracks: x -> (first row, last row)
    for x in range(3, 39, 3):
        x += rnd.choice((0, 1))
        y0 = rnd.randint(4, 8)
        cracks[x] = (y0, min(16, y0 + rnd.randint(5, 10)))
    for y in range(1, 17):
        flare = max(0, y - 13)  # the roots spread out over the last rows
        for x in range(2 - flare, 42 + flare):
            top = ((x + 0.5 - 22) / 20) ** 2 + ((y + 0.5 - 3) / 2.5) ** 2
            if y <= 5 and top <= 1:  # the cut face, seen slightly from above
                ring = ((x + 0.5 - 22) / 11) ** 2 + ((y + 0.5 - 3) / 1.4) ** 2
                fills[(x, y)] = "w" if 0.75 <= ring <= 1.25 else "h"
            elif y >= 3:
                in_crack = lambda cx: cx in cracks and cracks[cx][0] <= y <= cracks[cx][1]
                if x >= 39 + flare or in_crack(x) or y == 6 - (x % 2):
                    k = "c"
                elif in_crack(x + 1):
                    k = "B"  # lit ridge left of a crack
                else:
                    k = "b"
                fills[(x, y)] = k
    return outlined(44, 18, fills)


def glow(img, cx, cy, r):
    """Warm glow around the hot bar; keeps whichever pixel is brighter."""
    for y in range(max(0, int(cy - r)), min(img.height, int(cy + r) + 1)):
        for x in range(max(0, int(cx - r)), min(img.width, int(cx + r) + 1)):
            d = math.hypot(x - cx, (y - cy) * 1.3)
            if d < r:
                c = dither_pick(GLOW_RAMP, (1 - d / r) ** 1.6 * (len(GLOW_RAMP) - 1), x, y)
                if sum(hex2rgb(c)) > sum(img.getpixel((x, y))):
                    img.putpixel((x, y), hex2rgb(c))


def main(out, ig_out=None):
    img = new_canvas()
    background(img, [Spot(89, FLOOR, halo_rx=60, halo_ry=34, halo_rise=24, pool_rx=50)])

    sx, ax = 67, 52  # stump and anvil; both centred on x 88-89
    ay = FLOOR - 36  # the anvil's feet stand on the middle of the stump's cut face
    hot = (ax + 30, ay - 2)  # hottest point of the bar
    glow(img, *hot, 30)
    dust(img, [(89, FLOOR)], count=50, seed=3)

    shadow(img, sx + 1, sx + 42, FLOOR)
    blit(img, stump(), sx, FLOOR - 17, palette(WOOD_OAK, BARK))
    blit(img, anvil(), ax, ay, palette(IRON))
    blit(img, hot_bar(), ax + 18, ay - 4, HOT)
    blit(img, hammer(), ax + 43, ay - 6, palette(IRON, {"H": WOOD_OAK["h"], "W": WOOD_OAK["w"]}))

    for dx, dy, i in ((-6, -6, 0), (-9, -11, 1), (-14, -8, 2), (-3, -14, 1), (2, -9, 0), (5, -15, 1),
                      (9, -7, 0), (13, -12, 2), (-17, -15, 2), (17, -18, 2), (-1, -20, 2), (8, -22, 2)):
        x, y = hot[0] + dx, hot[1] + dy
        img.putpixel((x, y), hex2rgb(SPARK[i]))
        if i < 2:  # a short trail back towards the bar
            img.putpixel((x - (dx > 0) + (dx < 0), y + 1), hex2rgb(SPARK[i + 1]))

    save(img, out)
    if ig_out:
        instagram(img, TITLE, ig_out, art_scale=8, rows=(16, 104))
