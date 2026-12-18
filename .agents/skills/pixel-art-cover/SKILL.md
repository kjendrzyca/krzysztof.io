---
name: pixel-art-cover
description: Pixel-art covers (banners) for blog posts, drawn in code in the blog's moody palette and wired into the post's frontmatter, plus matching Instagram post graphics. Use when asked for a new post cover or banner, to change an existing pixel-art cover, or for an Instagram graphic promoting a post.
---

# Pixel-art cover

Covers are drawn pixel by pixel in Python: a 180x120 canvas, upscaled 12x with nearest-neighbour to 2160x1440 (3:2). This skill is the toolkit: `pixelart.py` holds the shared look (palette, sprite helpers, lit background, shadows, dust, upscaling, the Instagram layout), `render.py` runs a cover script, and `template.py` is the starting point for a new one. Each cover's script lives with its post as `content/blog/<slug>/banner.py`, next to the `banner.png` it draws, so any cover and its Instagram graphic can be re-rendered or changed later.

## Steps

1. **Scene.** Read the post and propose two or three scenes, each two to four simple objects that carry the post's point (example: two chairs facing each other -> an arrow -> the same chairs side by side). Wait for the user's pick before drawing, also when the request is only "make a cover". Done when the user has named or accepted a scene.
2. **Script.** For a new cover, copy `template.py` to `content/blog/<slug>/banner.py` and replace its sprite, layout and `TITLE`; to change a cover, edit its post's `banner.py`. Take canvas, palette, background, shadows, dust and saving from `pixelart.py`. Edit `pixelart.py` only for a change every cover should share; after such an edit, re-render every `content/blog/*/banner.py` and confirm each banner changed only as intended.
3. **Render and look.** From the repo root run `uv run <this skill's directory>/render.py content/blog/<slug>/banner.py <out.png>` (uv installs the dependencies from `render.py`'s header) and view the PNG with your image-reading tool. Iterate until every object has a readable silhouette against the background, slanted parts have continuous fills, and the composition is centred. Then show the user and iterate on their feedback.
4. **Place.** Render to `content/blog/<slug>/banner.png` and add to the post's frontmatter `banner: './banner.png'` and a `bannerAlt` with a short Polish description of the image.
5. **Preview.** `pnpm dev` copies content images to `public/images/` only at startup. With a server already running, copy the PNG to `public/images/blog/<slug>/banner.png` and delete `.next/dev/cache/images`: Next.js keeps optimised images on disk for hours, and a restart alone keeps serving the old banner. Ask the user to hard-refresh.
6. **Instagram** (when asked). Set `TITLE` in the cover script to the post title split into lines where it reads best, and call `instagram(img, TITLE, ig_out, ...)` after `save`, as `template.py` does. Give `render.py` a second output path: `<banner.png> <instagram.png>`; write the Instagram file outside `content/` and give the user its path. Look at it and tune `art_scale` (7 for a scene that fills the canvas, 8 for a smaller one) and `rows` (crop the art to the rows its scene actually uses) until the scene sits close under the title, the space above the title roughly matches the space below the scene, the title keeps clear side margins, and the art's edges melt into the dark with no visible seam.

## Style

- **Moody palette**: dark plum background with a vignette; behind each group of objects a soft halo, under it a warm light pool (`background(img, spots)` with one `Spot` per group); seeded dust specks (`dust`).
- Every object gets the near-black `OUTLINE`. Materials (`WOOD_*`) use `w` base, `h` highlight on the lit top side, `d` shade.
- Accents are few and muted: `CRIMSON`, `GOLD`, `TEAL`. Give each of a pair of objects its own accent, so the viewer can follow the same object across the scene.
- Secondary marks such as arrows use the `MUTED` ramp and 2 px lines: they guide the eye while the objects carry the picture.
- A dark material blends into the background: lighten its `w` and `h`, or move its `Spot` halo behind it, until the silhouette reads.

## Drawing reference

- A typical object is about 36 px tall. The canvas centre falls between x 89 and 90; centre symmetric compositions there.
- `Sprite.row(y, x0, inner, key)` draws outline, fill, outline. `Sprite.stick` draws a 3 px post or leg; pass `step((y_from, y_to, x), ...)` to slant it 1 px per segment, and the stick widens the shifting row so its fill stays continuous.
- `Sprite.mirrored()` flips a sprite for a facing pair. Sprite keys are any strings; the palette passed to `blit` maps them to colours (`palette(...)` adds the outline as `o`).
- Keep pixels hard: whole-pixel coordinates, flat colours, dithering via `dither_pick` for gradients.

## Instagram reference

- 1080x1350 (4:5) on the background's darkest colour. The title and the art below it form one block, centred vertically, `gap` px apart. The art is upscaled `art_scale` times and cropped to the width; its background fades into the dark at the top and bottom edges (objects stay untouched), and half of each fade counts as empty space when centring, so empty rows left in `rows` push the scene off centre.
- Title type matches the blog's `h1`: Geist weight 900, line-height 1.1, letter-spacing -0.03em, colour `TITLE_COLOR`. `instagram` picks the largest title size that fits between the side margins.
- The font is bundled in `fonts/` (SIL OFL, licence alongside). Text is shaped with HarfBuzz and drawn with FreeType, so kerning matches the browser.
