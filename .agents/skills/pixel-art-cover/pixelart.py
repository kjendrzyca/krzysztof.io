"""Shared look for pixel-art blog covers: canvas, palette, sprites, scene lighting, upscaling.

Cover scripts in covers/ import this module. Change it only for a look every cover should share.
"""
import math
import random
from dataclasses import dataclass
from pathlib import Path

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


# --- Instagram post ----------------------------------------------------------
# 1080x1350 (4:5): the post title on top, the cover art below it, fading into the dark.
# Title type matches the blog's h1: Geist 900, line-height 1.1, letter-spacing -0.03em.

FONT = Path(__file__).resolve().parent / "fonts" / "Geist[wght].ttf"
IG_SIZE = (1080, 1350)
TITLE_COLOR = "#f1e7d6"
_FADES = {hex2rgb(c) for c in BG_RAMP + HALO_RAMP + GLOW_RAMP + DUST}  # background, never objects


def _fade_edges(art, top_rows, bottom_rows):
    """Darken background pixels row by row toward BG_RAMP[0] at the art's top and bottom edges.

    A smooth per-row blend, not dithering: the art's own dither pattern stays, objects stay untouched.
    """
    dark = hex2rgb(BG_RAMP[0])
    for y in range(art.height):
        if y < top_rows:
            t = 1 - (y + 0.5) / top_rows
        elif y >= art.height - bottom_rows:
            t = 1 - (art.height - y - 0.5) / bottom_rows
        else:
            continue
        t = t * t * (3 - 2 * t)  # smoothstep
        for x in range(art.width):
            c = art.getpixel((x, y))
            if c in _FADES:
                art.putpixel((x, y), tuple(round(a + (b - a) * t) for a, b in zip(c, dark)))


def _shape(line, size, weight, tracking):
    """HarfBuzz shaping (kerning included). Returns [(glyph_id, x, y_offset)] and the line width in px."""
    import uharfbuzz as hb

    face = hb.Face(hb.Blob.from_file_path(str(FONT)))
    font = hb.Font(face)
    font.set_variations({"wght": weight})
    buf = hb.Buffer()
    buf.add_str(line)
    buf.guess_segment_properties()
    hb.shape(font, buf)
    k = size / face.upem
    glyphs, x = [], 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        glyphs.append((info.codepoint, x + pos.x_offset * k, pos.y_offset * k))
        x += pos.x_advance * k + tracking * size
    return glyphs, x - tracking * size


TITLE_WEIGHT, TITLE_TRACKING, TITLE_LINE_HEIGHT = 900, -0.03, 1.1


def _title_size(lines, width, max_size=110):
    """Largest size up to max_size at which every line fits the width."""
    size = max_size
    while size > 20 and max(_shape(line, size, TITLE_WEIGHT, TITLE_TRACKING)[1] for line in lines) > width:
        size -= 2
    return size


def _face(size):
    import freetype

    face = freetype.Face(str(FONT))
    face.set_var_design_coords((TITLE_WEIGHT,))
    face.set_char_size(int(size * 64))
    return face


def _cap_height(size):
    import freetype

    face = _face(size)
    face.load_char("H", freetype.FT_LOAD_NO_HINTING)
    return face.glyph.metrics.horiBearingY / 64


def title_height(lines, size):
    """From the cap line of the first line to the baseline of the last."""
    return _cap_height(size) + (len(lines) - 1) * size * TITLE_LINE_HEIGHT


def draw_title(img, lines, x0, x1, top, size):
    """Draw centred lines between x0 and x1; `top` is the cap line of the first line."""
    import freetype

    face = _face(size)
    baseline = top + _cap_height(size)
    color = hex2rgb(TITLE_COLOR)
    for line in lines:
        glyphs, width = _shape(line, size, TITLE_WEIGHT, TITLE_TRACKING)
        left = (x0 + x1 - width) / 2
        for gid, gx, gy in glyphs:
            face.load_glyph(gid, freetype.FT_LOAD_NO_HINTING | freetype.FT_LOAD_RENDER)
            g = face.glyph
            bm = g.bitmap
            if bm.width == 0:
                continue
            mask = Image.frombytes("L", (bm.width, bm.rows), bytes(bm.buffer), "raw", "L", bm.pitch)
            img.paste(color, (round(left + gx) + g.bitmap_left, round(baseline - gy) - g.bitmap_top), mask)
        baseline += size * TITLE_LINE_HEIGHT


def instagram(art, title_lines, out, art_scale=7, rows=None, fade_top=20, fade_bottom=10, gap=120, margin=100):
    """Compose the Instagram post from the 1x cover art (before save) and the post title lines.

    The title and the visible art form one block, centred vertically: the space above the title
    matches the space below the scene, and `gap` px separate the title from the art.
    rows=(y0, y1) keeps only those art rows: crop empty space so the scene sits close under the title.
    The art is upscaled art_scale times and cropped to the post width (its dark sides go first);
    its background fades into the dark at the top and bottom edges, so half of each fade counts as empty.
    """
    art = art.crop((0, rows[0], art.width, rows[1])) if rows else art.copy()
    _fade_edges(art, fade_top, fade_bottom)
    big = art.resize((art.width * art_scale, art.height * art_scale), Image.NEAREST)
    crop = (big.width - IG_SIZE[0]) // 2
    big = big.crop((crop, 0, crop + IG_SIZE[0], big.height))

    size = _title_size(title_lines, IG_SIZE[0] - 2 * margin)
    title_h = title_height(title_lines, size)
    hidden_top, hidden_bottom = fade_top * art_scale / 2, fade_bottom * art_scale / 2
    visible_h = big.height - hidden_top - hidden_bottom
    top = (IG_SIZE[1] - (title_h + gap + visible_h)) / 2

    canvas = Image.new("RGB", IG_SIZE, hex2rgb(BG_RAMP[0]))
    canvas.paste(big, (0, round(top + title_h + gap - hidden_top)))
    draw_title(canvas, title_lines, margin, IG_SIZE[0] - margin, top, size)
    canvas.save(out)
