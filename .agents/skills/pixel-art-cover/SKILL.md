---
name: pixel-art-cover
description: Pixel-art covers (banners) for blog posts, drawn in code in the blog's moody palette and wired into the post's frontmatter. Use when asked for a new post cover or banner, or to change an existing pixel-art cover.
---

# Pixel-art cover

Covers are drawn pixel by pixel in Python: a 180x120 canvas, upscaled 12x with nearest-neighbour to 2160x1440 (3:2). `pixelart.py` holds the shared look: palette, sprite helpers, lit background, shadows, dust, upscaling. Each cover is one script in `covers/`, named after the post slug, so any cover can be re-rendered or changed later.

## Steps

1. **Scene.** Read the post. Settle with the user on one scene: two to four simple objects that carry the post's point (example: two chairs facing each other -> an arrow -> the same chairs side by side). Done when the user has named or accepted the scene.
2. **Script.** Copy the closest script in `covers/` to `covers/<slug>.py` and redraw its sprites and layout. Take canvas, palette, background, shadows, dust and saving from `pixelart.py`. Edit `pixelart.py` only for a change every cover should share, and re-render the existing covers after such an edit to confirm they still look right.
3. **Render and look.** Run `uv run <this skill's directory>/covers/<slug>.py <out.png>` (uv installs Pillow from the script header) and view the PNG with your image-reading tool. Iterate until every object has a readable silhouette against the background, slanted parts have continuous fills, and the composition is centred. Then show the user and iterate on their feedback.
4. **Place.** Render to `content/blog/<slug>/banner.png` and add to the post's frontmatter `banner: './banner.png'` and a `bannerAlt` with a short Polish description of the image.
5. **Preview.** `pnpm dev` copies content images to `public/images/` only at startup. With a server already running, copy the PNG to `public/images/blog/<slug>/banner.png` and delete `.next/dev/cache/images`: Next.js keeps optimised images on disk for hours, and a restart alone keeps serving the old banner. Ask the user to hard-refresh.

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
