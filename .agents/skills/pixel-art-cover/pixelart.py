"""Shared look for pixel-art blog covers: canvas, palette, sprites, scene lighting, upscaling.

Cover scripts in covers/ import this module. Change it only for a look every cover should share.
"""
import math
import random
from dataclasses import dataclass

from PIL import Image

# 3:2 canvas, upscaled 12x with nearest-neighbour -> 2160x1440
W, H, SCALE = 180, 120, 12

# --- palette ---------------------------------------------------------------

OUTLINE = "#0c0910"
BG_RAMP = ["#09070e", "#100c18", "#181224", "#211830", "#2b1f3b"]  # dark -> light
HALO_RAMP = ["#211830", "#2b1f3b", "#372846", "#433252"]
GLOW_RAMP = ["#2b1f3b", "#3d2438", "#56303a", "#74423a", "#93583f"]
SHADOW = "#07050a"
DUST = ["#f0c27a", "#b07a58", "#6e4a52"]  # bright speck first
MUTED = ["#3f3146", "#54425a", "#7d6670"]  # faint -> visible; arrows, connectors

# Materials: w base, h highlight (lit side), d shade.
WOOD_OAK = {"w": "#7a4e32", "h": "#d0904e", "d": "#4a2c20"}
WOOD_DARK = {"w": "#5e3d37", "h": "#b47a5c", "d": "#3a2426"}
# Accents: C highlight, c base, k shade.
CRIMSON = {"C": "#d0484a", "c": "#8e1f2d", "k": "#56111f"}
GOLD = {"C": "#ecb556", "c": "#a8712c", "k": "#64401f"}
TEAL = {"C": "#5fb3ad", "c": "#2b6b74", "k": "#18404c"}


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def palette(*parts):
    """Merge material/accent dicts into one sprite palette with the shared outline as "o"."""
    merged = {"o": OUTLINE}
    for part in parts:
        merged.update(part)
    return merged


# --- sprites ---------------------------------------------------------------

class Sprite:
    """A small pixel grid of palette keys. Draw with the helpers, then blit with a palette."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.px = {}

    def set(self, x, y, k):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[(x, y)] = k

    def hline(self, y, x0, x1, k):
        for x in range(x0, x1 + 1):
            self.set(x, y, k)

    def row(self, y, x0, inner, k_inner, k_edge="o"):
        """Outline pixel, `inner` fill pixels, outline pixel."""
        self.set(x0, y, k_edge)
        self.hline(y, x0 + 1, x0 + inner, k_inner)
        self.set(x0 + inner + 1, y, k_edge)

    def stick(self, y0, y1, xfun, fill="w", foot=True):
        """3px post or leg (outline, fill, outline) from y0 to y1; xfun(y) gives its left edge.

        Where xfun shifts by 1px the row is widened, so a slanted stick keeps a continuous fill.
        """
        for y in range(y0, y1 + 1):
            x = xfun(y)
            nx = xfun(y + 1) if y < y1 else x
            lo, hi = min(x, nx), max(x, nx)
            self.row(y, lo, 1 + hi - lo, fill)
        if foot:
            x = xfun(y1)
            self.hline(y1, x, x + 2, "o")

    def mirrored(self):
        m = Sprite(self.w, self.h)
        for (x, y), k in self.px.items():
            m.px[(self.w - 1 - x, y)] = k
        return m


def step(*ranges):
    """Slant helper for Sprite.stick: step((y_from, y_to, x), ...) -> function y -> x."""
    def f(y):
        for a, b, x in ranges:
            if a <= y <= b:
                return x
        raise ValueError(y)
    return f


def blit(img, sprite, ox, oy, pal):
    for (x, y), k in sprite.px.items():
        img.putpixel((ox + x, oy + y), hex2rgb(pal[k]))


# --- scene -----------------------------------------------------------------

BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def dither_pick(ramp, level, x, y):
    """Ordered (Bayer 4x4) dithering between neighbouring ramp colours."""
    level = max(0.0, min(level, len(ramp) - 1 - 1e-9))
    i = int(level)
    frac = level - i
    threshold = (BAYER[y % 4][x % 4] + 0.5) / 16
    return ramp[i + 1] if frac > threshold else ramp[i]


@dataclass
class Spot:
    """A lit area for one group of objects standing on the floor at (cx, floor_y)."""
    cx: int
    floor_y: int
    halo_rx: int = 50
    halo_ry: int = 24
    halo_rise: int = 17  # halo centre sits this far above the floor
    pool_rx: int = 42
    pool_ry: int = 7


def new_canvas():
    return Image.new("RGB", (W, H))


def background(img, spots):
    """Vignette, a soft halo behind each spot (keeps dark objects readable), a warm pool under it."""
    cx, cy = W / 2, H / 2
    for y in range(H):
        for x in range(W):
            d = math.hypot((x - cx) / (W * 0.62), (y - cy) / (H * 0.75))
            color = dither_pick(BG_RAMP, (1 - min(d, 1)) * (len(BG_RAMP) - 1), x, y)
            for s in spots:
                hs = 1 - ((x - s.cx) / s.halo_rx) ** 2 - ((y - (s.floor_y - s.halo_rise)) / s.halo_ry) ** 2
                if hs > 0:
                    color = max(color, dither_pick(HALO_RAMP, hs * (len(HALO_RAMP) - 1), x, y),
                                key=lambda c: sum(hex2rgb(c)))
            for s in spots:
                ps = 1 - ((x - s.cx) / s.pool_rx) ** 2 - ((y - s.floor_y) / s.pool_ry) ** 2
                if ps > 0:
                    color = dither_pick(GLOW_RAMP, ps * (len(GLOW_RAMP) - 1) * 1.05, x, y)
            img.putpixel((x, y), hex2rgb(color))


def dust(img, centers, count=70, seed=7):
    """Seeded dust specks, bright near the centers, dim further out, none far away."""
    rnd = random.Random(seed)
    for _ in range(count):
        x, y = rnd.randrange(W), rnd.randrange(H)
        near = min(math.hypot(x - px, (y - py) * 2.2) for px, py in centers)
        if near < 60:
            img.putpixel((x, y), hex2rgb(DUST[0] if near < 28 else rnd.choice(DUST[1:])))


def shadow(img, x0, x1, floor_y):
    """Two-row contact shadow under an object spanning x0..x1."""
    for x in range(x0, x1 + 1):
        img.putpixel((x, floor_y), hex2rgb(SHADOW))
    for x in range(x0 + 2, x1 - 1):
        img.putpixel((x, floor_y + 1), hex2rgb(SHADOW))


def save(img, out):
    img.resize((W * SCALE, H * SCALE), Image.NEAREST).save(out)
