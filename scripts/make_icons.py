"""İkonlar: mercan zemin üstünde p orbitali (iki lob) ve çekirdek."""
from pathlib import Path
from PIL import Image, ImageDraw
import math

OUT = Path(__file__).resolve().parent.parent / "icons"
BG, INK, WHITE, BLUE = "#ff7d5c", "#1c1517", "#ffffff", "#74b6ff"

def draw(size, scale, radius):
    n = size * 4
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, n - 1, n - 1], n * radius, fill=BG)
    c, r = n / 2, n * scale
    for s in (-1, 1):  # lob: r(açı) ~ cos²
        pts = []
        for i in range(181):
            a = math.radians(i - 90)
            q = r * math.cos(a) ** 0.9 if i not in (0, 180) else 0
            pts.append((c + q * math.sin(a) * 1.05, c + s * q * math.cos(a)))
        d.polygon(pts, fill=INK)
    k = r * 0.2
    d.ellipse([c - k, c - k, c + k, c + k], fill=WHITE, outline=INK, width=int(r * 0.06))
    e, x, y = r * 0.13, c + r * 0.12, c - r * 0.62
    d.ellipse([x - e, y - e, x + e, y + e], fill=BLUE)
    return im.resize((size, size), Image.LANCZOS)

draw(192, 0.42, 0.22).save(OUT / "icon-192.png")
draw(512, 0.42, 0.22).save(OUT / "icon-512.png")
draw(512, 0.33, 0).convert("RGB").save(OUT / "maskable-512.png")
