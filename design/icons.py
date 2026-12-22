"""Draws the PNG/ICO icons from the same shapes as favicon.svg. Run from the repo root: python3 design/icons.py"""
from PIL import Image, ImageDraw

NIGHT, SUN, LINE = (16, 19, 28, 255), (255, 176, 32, 255), (238, 240, 244, 191)


def icon(size, rounded):
    s = 8  # supersample, then shrink for smooth edges
    n = 64 * s
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, n - 1, n - 1], radius=14 * s if rounded else 0, fill=NIGHT)
    sun = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    ImageDraw.Draw(sun).ellipse([(32 - 17) * s, (42 - 17) * s, (32 + 17) * s, (42 + 17) * s], fill=SUN)
    sun = sun.crop((0, 0, n, 42 * s))  # the half below the horizon is hidden
    im.alpha_composite(sun, (0, 0))
    d.rounded_rectangle([8 * s, 41 * s, 56 * s, int(43.5 * s)], radius=int(1.25 * s), fill=LINE)
    return im.resize((size, size), Image.LANCZOS)


icon(180, rounded=False).convert("RGB").save("apple-touch-icon.png")  # iOS rounds the corners itself
icon(64, rounded=True).save("favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
