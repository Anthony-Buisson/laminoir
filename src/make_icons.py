"""App icons for LAMINOIR: two steel rollers squeezing a glowing slab, the festival's emblem.
Usage: python3 src/make_icons.py <BigShoulders.ttf> icons/
"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT, OUT = sys.argv[1], sys.argv[2].rstrip("/")
S = 1024


def emblem(size, label=True):
    img = Image.new("RGBA", (S, S), (12, 9, 8, 255))
    d = ImageDraw.Draw(img)
    # glowing slab passing between the rollers
    slab_y = S * .44 if label else S * .5
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.rectangle([0, slab_y - 40, S, slab_y + 40], fill=(255, 120, 30, 255))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(50)))
    d.rectangle([0, slab_y - 22, S, slab_y + 22], fill=(255, 140, 40, 255))
    d.rectangle([0, slab_y - 8, S, slab_y + 8], fill=(255, 222, 150, 255))
    # two rollers, upper and lower, rust steel with a rim light
    r = S * .2
    for cy in (slab_y - 22 - r, slab_y + 22 + r):
        cx = S / 2
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 32, 16, 255), outline=(200, 96, 40, 255), width=10)
        d.ellipse([cx - r * .62, cy - r * .62, cx + r * .62, cy + r * .62], outline=(130, 58, 24, 255), width=8)
        d.ellipse([cx - r * .16, cy - r * .16, cx + r * .16, cy + r * .16], fill=(20, 12, 9, 255), outline=(200, 96, 40, 255), width=6)
    if label:
        f = ImageFont.truetype(FONT, 170)
        f.set_variation_by_axes([900])
        text = "LAMINOIR"
        w = d.textlength(text, font=f)
        d.text(((S - w) / 2, S * .79), text, font=f, fill=(242, 232, 222, 255))
    return img.resize((size, size), Image.LANCZOS)


emblem(512).convert("RGB").save(f"{OUT}/icon-512.png")
emblem(192).convert("RGB").save(f"{OUT}/icon-192.png")
emblem(180).convert("RGB").save(f"{OUT}/apple-touch-icon.png")
emblem(1024, label=False).save(f"{OUT}/emblem.png")
print("ok")
