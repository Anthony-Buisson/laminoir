"""App icons for LAMINOIR: two steel rollers squeezing a glowing slab, the festival's emblem.

No text: the home screen already shows the name under the icon. The rollers stay inside the
centre 80 % so the maskable icon survives any mask shape.
Usage: python3 src/make_icons.py icons/
"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = sys.argv[1].rstrip("/")
S = 1024
yy, xx = np.mgrid[0:S, 0:S].astype(float)


def blend(base, color, alpha):
    """Paint an RGB colour over base with a per-pixel alpha (0..1)."""
    a = np.clip(alpha, 0, 1)[..., None]
    return base * (1 - a) + np.array(color, float) * a


def emblem():
    # Warm black, lit from the slab in the middle
    glow = np.exp(-((yy - S / 2) / (S * .22)) ** 2) * np.exp(-((xx - S / 2) / (S * .75)) ** 2)
    img = blend(np.full((S, S, 3), (12, 9, 8), float), (120, 40, 10), glow * .55)

    slab_h = S * .03
    r = S * .2
    for side in (-1, 1):
        cy = S / 2 + side * (slab_h + r)
        cx = S / 2
        d = np.hypot(xx - cx, yy - cy) / r
        disc = np.clip((1 - d) * r / 1.5, 0, 1)  # antialiased edge
        # Brushed steel lit from the top left, a hot rim on the side facing the slab
        light = np.clip(((cx - xx) + (cy - yy)) / (2 * r) + .5, 0, 1)
        body = blend(np.full((S, S, 3), (34, 32, 34), float), (120, 116, 118), light ** 2 * .8)
        facing = np.clip(-side * (yy - cy) / r, 0, 1)
        body = blend(body, (255, 120, 35), facing ** 3 * np.clip((d - .55) / .45, 0, 1) ** 2)
        # Flange, six bolts and the axle
        body = blend(body, (14, 12, 12), np.clip(1 - abs(d - .7) * r / 5, 0, 1))
        for k in range(6):
            a = np.pi / 6 + k * np.pi / 3
            bx, by = cx + np.cos(a) * r * .45, cy + np.sin(a) * r * .45
            body = blend(body, (14, 12, 12), np.clip((r * .06 - np.hypot(xx - bx, yy - by)) / 1.5, 0, 1))
        body = blend(body, (150, 146, 148), np.clip((.2 - d) * r / 1.5, 0, 1))
        body = blend(body, (14, 12, 12), np.clip((.1 - d) * r / 1.5, 0, 1))
        img = img * (1 - disc[..., None]) + body * disc[..., None]

    # The slab: white-hot core fading to orange, bleeding a little light around it
    dy = np.abs(yy - S / 2)
    img = blend(img, (255, 100, 25), np.exp(-(dy / (S * .06)) ** 2) * .55)
    img = blend(img, (255, 150, 50), np.clip((slab_h - dy) / 2, 0, 1))
    img = blend(img, (255, 235, 180), np.clip((slab_h * .35 - dy) / 2, 0, 1))

    out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    # Sparks thrown off where the slab leaves the rollers: short streaks fanning out on both sides
    sparks = Image.new("RGB", (S, S))
    draw = ImageDraw.Draw(sparks)
    rng = np.random.default_rng(27)
    for _ in range(36):
        side = rng.choice((-1, 1))
        x0 = S / 2 + side * rng.uniform(S * .21, S * .25)
        y0 = S / 2 + rng.normal(0, S * .012)
        ang = rng.normal(0, .5)
        ln = rng.uniform(S * .04, S * .12)
        x1, y1 = x0 + side * np.cos(ang) * ln, y0 + np.sin(ang) * ln
        draw.line([(x0, y0), (x1, y1)], fill=(255, 210, 140), width=int(rng.uniform(2, 5)))
    sparks = np.asarray(sparks.filter(ImageFilter.GaussianBlur(2)), float) * 1.6
    out = Image.fromarray(np.clip(np.maximum(np.asarray(out, float), sparks), 0, 255).astype(np.uint8))
    return out


big = emblem()
for size, name in ((512, "icon-512.png"), (192, "icon-192.png"), (180, "apple-touch-icon.png"), (1024, "emblem.png")):
    big.resize((size, size), Image.LANCZOS).save(f"{OUT}/{name}")
print("ok")
