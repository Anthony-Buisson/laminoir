"""Background for the fictional LAMINOIR festival: a rusted steelworks hall at night.

Roof truss and I-beam pillars in silhouette against a molten glow, rust stains, sparks,
haze, and a darkened centre so the timetable stays readable.
Usage: python3 src/make_bg.py bg.jpg
"""
import math
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageChops

W, H = 1200, 2100
rng = random.Random(27)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def radial(size, cx, cy, rx, ry, color, power=2.0):
    """RGBA layer: an elliptic glow fading out from (cx, cy)."""
    w, h = size
    small = Image.new("L", (w // 4, h // 4))
    px = small.load()
    for y in range(small.height):
        for x in range(small.width):
            d = math.hypot((x * 4 - cx) / rx, (y * 4 - cy) / ry)
            px[x, y] = int(255 * max(0.0, 1 - d) ** power)
    mask = small.resize(size, Image.BICUBIC)
    layer = Image.new("RGBA", size, color + (0,))
    layer.putalpha(mask)
    return layer


# 1. Base: warm black, a touch lighter at the top where the furnace glows
img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=lerp((22, 12, 8), (6, 5, 5), min(1, t * 1.6)))
img = img.convert("RGBA")

# 2. Molten glow behind the roof, and a lower ember glow at the bottom
img.alpha_composite(radial((W, H), W * .5, 120, 900, 620, (255, 110, 30), 1.6))
img.alpha_composite(radial((W, H), W * .5, 40, 420, 260, (255, 190, 90), 2.2))
img.alpha_composite(radial((W, H), W * .5, H + 80, 900, 520, (200, 60, 20), 2.0))

# 2b. Corrugated steel wall: vertical ribs, stronger towards the sides
ribs = Image.new("RGBA", (W, H), (0, 0, 0, 0))
rbd = ImageDraw.Draw(ribs)
for x in range(0, W, 16):
    rbd.rectangle([x, 0, x + 5, H], fill=(255, 170, 120, 255))
    rbd.rectangle([x + 9, 0, x + 12, H], fill=(0, 0, 0, 255))
side = Image.new("L", (W, 1))
for x in range(W):
    side.putpixel((x, 0), int(26 * (abs(x - W / 2) / (W / 2)) ** 1.3 + 4))
ribs.putalpha(ImageChops.multiply(ribs.getchannel("A"), side.resize((W, H))))
img.alpha_composite(ribs.filter(ImageFilter.GaussianBlur(1.2)))

# 3. Rust stains: soft blotches, mostly on the edges
rust = Image.new("RGBA", (W, H), (0, 0, 0, 0))
rd = ImageDraw.Draw(rust)
palette = [(150, 56, 18), (180, 76, 26), (110, 38, 12), (200, 96, 36)]
for _ in range(260):
    x = rng.choice([rng.uniform(-80, 260), rng.uniform(W - 260, W + 80), rng.uniform(0, W)])
    y = rng.uniform(0, H)
    r = rng.uniform(20, 120)
    a = rng.randint(30, 70)
    rd.ellipse([x - r, y - r * rng.uniform(.5, 1.4), x + r, y + r], fill=rng.choice(palette) + (a,))
rust = rust.filter(ImageFilter.GaussianBlur(28))
img.alpha_composite(rust)

# 4. Steel silhouettes: roof truss, two I-beam pillars, chimneys against the glow
steel = (10, 8, 7, 255)
edge = (196, 92, 36, 140)  # rim light caught from the furnace
sil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(sil)

# chimneys and stacks behind the roof
for cx, cw, top in [(170, 46, 40), (250, 30, 150), (930, 52, 20), (1030, 34, 120), (560, 26, 210)]:
    sd.rectangle([cx - cw // 2, top, cx + cw // 2, 420], fill=steel)
    sd.line([cx - cw // 2, top, cx - cw // 2, 420], fill=edge, width=2)
    for k in range(top + 30, 420, 60):
        sd.rectangle([cx - cw // 2 - 3, k, cx + cw // 2 + 3, k + 6], fill=steel)

# roof truss: a top and bottom chord with Warren diagonals, spanning the width
y_top, y_bot = 330, 430
sd.rectangle([0, y_top - 10, W, y_top + 6], fill=steel)
sd.rectangle([0, y_bot - 6, W, y_bot + 10], fill=steel)
step = 90
for i, x in enumerate(range(-step, W + step, step)):
    a, b = (x, y_top), (x + step, y_bot)
    if i % 2:
        a, b = (x, y_bot), (x + step, y_top)
    sd.line([a, b], fill=steel, width=9)
    sd.line([(x, y_top), (x, y_bot)], fill=steel, width=6)
sd.line([0, y_top - 10, W, y_top - 10], fill=edge, width=2)
# rivets on the lower chord
for x in range(20, W, 45):
    sd.ellipse([x - 3, y_bot - 2, x + 3, y_bot + 4], fill=(70, 34, 16, 255))

# hanging chains and a hook from the truss
for x, ln in [(300, 260), (880, 340)]:
    for y in range(y_bot + 10, y_bot + ln, 14):
        sd.ellipse([x - 4, y, x + 4, y + 12], outline=steel, width=3)
    sd.arc([x - 16, y_bot + ln - 4, x + 14, y_bot + ln + 26], 0, 200, fill=steel, width=6)


def ibeam(x0, width):
    flange = 14
    sd.rectangle([x0, y_bot, x0 + flange, H], fill=steel)
    sd.rectangle([x0 + width - flange, y_bot, x0 + width, H], fill=steel)
    sd.rectangle([x0 + width // 2 - 5, y_bot, x0 + width // 2 + 5, H], fill=steel)
    for y in range(y_bot + 40, H, 140):  # cross plates and rivets
        sd.rectangle([x0, y, x0 + width, y + 10], fill=steel)
        for k in (8, width - 8):
            sd.ellipse([x0 + k - 3, y + 2, x0 + k + 3, y + 8], fill=(80, 38, 18, 255))
    sd.line([x0 + width, y_bot, x0 + width, H], fill=(150, 70, 30, 90), width=2)


ibeam(-20, 74)
ibeam(W - 54, 74)
sil = sil.filter(ImageFilter.GaussianBlur(0.6))
img.alpha_composite(sil)

# 5. Haze drifting under the roof
haze = Image.new("RGBA", (W, H), (0, 0, 0, 0))
hd = ImageDraw.Draw(haze)
for _ in range(70):
    x, y = rng.uniform(-100, W + 100), rng.uniform(380, 900)
    r = rng.uniform(80, 220)
    hd.ellipse([x - r * 1.8, y - r * .5, x + r * 1.8, y + r * .5], fill=(255, 140, 70, rng.randint(6, 14)))
img.alpha_composite(haze.filter(ImageFilter.GaussianBlur(40)))

# 6. Sparks: glowing embers falling from the roof on curved paths, denser on the sides
sp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
spd = ImageDraw.Draw(sp)
for _ in range(110):
    r = rng.random()
    x = rng.uniform(60, 340) if r < .42 else rng.uniform(W - 340, W - 60) if r < .84 else rng.uniform(340, W - 340)
    y = y_bot + abs(rng.gauss(0, 360))
    col = rng.choice([(255, 200, 110), (255, 150, 60), (255, 236, 180)])
    vx, ln = rng.uniform(-1.2, 1.2), rng.uniform(10, 44)
    pts = [(x + vx * k * k * .02, y - k) for k in range(int(ln))]
    for i in range(len(pts) - 1):
        a = int(220 * (1 - i / len(pts)))
        spd.line([pts[i], pts[i + 1]], fill=col + (a,), width=2)
    spd.ellipse([x - 2.5, y - 2.5, x + 2.5, y + 2.5], fill=col + (255,))
glow = sp.filter(ImageFilter.GaussianBlur(6))
img.alpha_composite(glow)
img.alpha_composite(glow)
img.alpha_composite(sp)

# 7. Grain, then darken the centre column where the timetable sits
noise = Image.effect_noise((W, H), 22).convert("RGBA")
noise.putalpha(14)
img.alpha_composite(noise)
band = Image.new("L", (W, 1))
for x in range(W):
    band.putpixel((x, 0), int(150 * max(0.0, 1 - abs(x - W / 2) / (W * .42)) ** .8))
fall = Image.new("L", (1, H))
for y in range(H):
    fall.putpixel((0, y), int(255 * min(1.0, max(0.0, (y - 380) / 400))))
dark = Image.new("RGBA", (W, H), (4, 3, 3, 0))
dark.putalpha(ImageChops.multiply(band.resize((W, H)), fall.resize((W, H))))
img.alpha_composite(dark)
vign = radial((W, H), W * .5, H * .5, W * .95, H * .8, (0, 0, 0), 1.0)
inv = Image.new("RGBA", (W, H), (0, 0, 0, 0))
inv.putalpha(ImageChops.invert(vign.getchannel("A")).point(lambda v: int(v * .7)))
img.alpha_composite(inv)

img.convert("RGB").save(sys.argv[1], quality=80, optimize=True, progressive=True)
print("saved", sys.argv[1])
