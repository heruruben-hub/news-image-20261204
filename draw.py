#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up 4 December 2026.

All artwork is original vector-style shapes drawn with PIL; no photos.
Stories are the day's widely reported headlines (see README for sources).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (26, 26, 46)
RED = (178, 34, 52)
GREY = (90, 90, 100)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu/",
    "/usr/share/fonts/truetype/liberation/",
    "/usr/share/fonts/truetype/noto/",
]


def font(names, size):
    for name in names:
        for d in FONT_DIRS:
            path = os.path.join(d, name)
            if os.path.exists(path):
                return ImageFont.truetype(path, size)
    return ImageFont.load_default()


SERIF = ["DejaVuSerif-Bold.ttf", "LiberationSerif-Bold.ttf"]
SANS_B = ["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf", "NotoSans-Bold.ttf"]
SANS = ["DejaVuSans.ttf", "LiberationSans-Regular.ttf", "NotoSans-Regular.ttf"]


def center_text(d, cx, y, text, fnt, fill=INK):
    box = d.textbbox((0, 0), text, font=fnt)
    d.text((cx - (box[2] - box[0]) / 2 - box[0], y), text, font=fnt, fill=fill)
    return box[3] - box[1]


def icon_climate(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 214, 165))
    cx, cy, r = x + w * 0.30, y + h * 0.42, 34
    for a in range(0, 360, 30):
        rad = math.radians(a)
        d.line([cx + math.cos(rad) * (r + 6), cy + math.sin(rad) * (r + 6),
                cx + math.cos(rad) * (r + 20), cy + math.sin(rad) * (r + 20)],
               fill=(230, 126, 34), width=6)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(243, 156, 18))
    # thermometer
    tx = x + w * 0.68
    d.rounded_rectangle([tx - 13, y + 14, tx + 13, y + h - 34], 13,
                        fill=(255, 255, 255), outline=INK, width=3)
    d.rectangle([tx - 7, y + 34, tx + 7, y + h - 40], fill=RED)
    d.ellipse([tx - 20, y + h - 52, tx + 20, y + h - 12], fill=RED, outline=INK, width=3)
    # heat waves along the bottom
    for row in range(2):
        pts = [(x + 18 + i * 8, y + h - 26 + row * 14 + math.sin(i / 2.2) * 5)
               for i in range(int((w - 36) / 8))]
        d.line(pts, fill=(41, 128, 185), width=5)


def icon_ukraine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 240))
    # building skyline
    base = y + h - 16
    for bx, bw, bh in [(0.08, 0.16, 0.55), (0.27, 0.14, 0.75), (0.44, 0.18, 0.45), (0.65, 0.14, 0.65)]:
        d.rectangle([x + w * bx, base - h * bh, x + w * (bx + bw), base], fill=(52, 73, 94))
        for wy in range(3):
            for wx in range(2):
                wxp = x + w * bx + 10 + wx * (w * bw - 26)
                wyp = base - h * bh + 10 + wy * 22
                if wyp < base - 14:
                    d.rectangle([wxp, wyp, wxp + 10, wyp + 12], fill=(241, 196, 15))
    d.line([x + 8, base, x + w - 8, base], fill=INK, width=4)
    # burst in the sky
    cx, cy = x + w * 0.84, y + h * 0.30
    for a in range(0, 360, 45):
        rad = math.radians(a)
        d.line([cx + math.cos(rad) * 10, cy + math.sin(rad) * 10,
                cx + math.cos(rad) * 34, cy + math.sin(rad) * 34], fill=RED, width=7)
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(243, 156, 18))


def icon_rupiah(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 240, 222))
    # coin
    cx, cy, r = x + w * 0.24, y + h * 0.48, 40
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(241, 196, 15), outline=(183, 149, 11), width=5)
    center_text(d, cx, cy - 20, "Rp", font(SANS_B, 38), fill=(125, 102, 8))
    # falling chart
    pts = [(x + w * 0.48, y + h * 0.28), (x + w * 0.62, y + h * 0.44),
           (x + w * 0.74, y + h * 0.38), (x + w * 0.90, y + h * 0.72)]
    d.line(pts, fill=RED, width=8, joint="curve")
    ex, ey = pts[-1]
    d.polygon([(ex + 4, ey + 16), (ex - 22, ey - 2), (ex + 8, ey - 14)], fill=RED)
    for px, py in pts[:-1]:
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=(255, 255, 255), outline=RED, width=4)


def icon_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(35, 40, 60))
    cx, cy, s = x + w / 2, y + h / 2, 36
    for i in range(-2, 3):
        off = i * 24
        d.line([cx + off, cy - s - 22, cx + off, cy - s], fill=(0, 200, 160), width=6)
        d.line([cx + off, cy + s, cx + off, cy + s + 22], fill=(0, 200, 160), width=6)
        d.line([cx - s - 22, cy + off, cx - s, cy + off], fill=(0, 200, 160), width=6)
        d.line([cx + s, cy + off, cx + s + 22, cy + off], fill=(0, 200, 160), width=6)
    d.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], 10,
                        fill=(20, 24, 38), outline=(0, 200, 160), width=5)
    center_text(d, cx, cy - 24, "AI", font(SANS_B, 44), fill=(0, 220, 175))
    # question mark of the hearing
    d.text((x + w * 0.80, y + 10), "?", font=font(SERIF, 56), fill=(241, 196, 15))


def icon_nepal(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(209, 231, 245))
    # Himalaya peaks with snow caps
    peaks = [(0.02, 0.95, 0.30, 0.18, 0.55, 0.95), (0.38, 0.95, 0.62, 0.08, 0.88, 0.95),
             (0.70, 0.95, 0.88, 0.30, 1.0, 0.95)]
    for x1, y1, xp, yp, x2, y2 in peaks:
        d.polygon([(x + w * x1, y + h * y1), (x + w * xp, y + h * yp), (x + w * x2, y + h * y2)],
                  fill=(93, 109, 126))
        d.polygon([(x + w * (xp - 0.055), y + h * (yp + 0.16)), (x + w * xp, y + h * yp),
                   (x + w * (xp + 0.055), y + h * (yp + 0.16)),
                   (x + w * xp, y + h * (yp + 0.10))], fill=(255, 255, 255))
    # flood waves
    for row in range(2):
        pts = [(x + 10 + i * 8, y + h - 24 + row * 13 + math.sin(i / 2.0 + row) * 5)
               for i in range(int((w - 20) / 8))]
        d.line(pts, fill=(31, 97, 141), width=6)


def icon_diplomacy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 230, 220))
    # two flag poles leaning together
    for fx, colour in [(0.30, (192, 57, 43)), (0.70, (36, 64, 140))]:
        px = x + w * fx
        d.line([px, y + 16, px, y + h - 14], fill=INK, width=6)
        d.ellipse([px - 7, y + 8, px + 7, y + 22], fill=(241, 196, 15))
    d.polygon([(x + w * 0.30, y + 24), (x + w * 0.52, y + 40), (x + w * 0.30, y + 62)],
               fill=(192, 57, 43))
    d.polygon([(x + w * 0.70, y + 24), (x + w * 0.48, y + 40), (x + w * 0.70, y + 62)],
               fill=(36, 64, 140))
    # handshake-ish joined arcs at the base
    d.arc([x + w * 0.30, y + h - 62, x + w * 0.58, y + h - 8], 200, 340, fill=INK, width=7)
    d.arc([x + w * 0.42, y + h - 62, x + w * 0.70, y + h - 8], 200, 340, fill=INK, width=7)


PANELS = [
    ("CLIMATE", RED, icon_climate,
     ["Record El Niño", "rolls into 2027"],
     "WMO: strongest ever; Nov passed 2°C"),
    ("UKRAINE WAR", (36, 64, 140), icon_ukraine,
     ["Rubio warns war", "could widen"],
     "NATO talks; Kyiv strike hits embassy"),
    ("INDONESIA", (39, 120, 70), icon_rupiah,
     ["Rupiah hits", "a record low"],
     "18,437 per dollar; BI steps in"),
    ("TECH", (0, 140, 115), icon_chip,
     ["Nvidia chief grilled", "over China chips"],
     "Senators press Huang on smuggling"),
    ("NEPAL", (31, 97, 141), icon_nepal,
     ["Flood toll rises", "to 5,366"],
     "3,915 missing declared dead"),
    ("ASIA DIPLOMACY", (150, 80, 30), icon_diplomacy,
     ["Kim meets Xi", "in Beijing"],
     "First state visit; closer ties pledged"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 10], fill=INK)
    center_text(d, W / 2, 22, "THE WORLD TODAY", font(SERIF, 66))
    center_text(d, W / 2, 102, "Friday, 4 December 2026", font(SANS_B, 42), fill=RED)
    d.line([32, 162, W - 32, 162], fill=INK, width=4)
    d.line([32, 170, W - 32, 170], fill=INK, width=2)

    # 2 x 3 story panels
    margin, gap = 32, 16
    pw = (W - 2 * margin - gap) // 2          # 472
    ph = 252
    top = 184
    for i, (kicker, colour, icon, headline, sub) in enumerate(PANELS):
        px = margin + (i % 2) * (pw + gap)
        py = top + (i // 2) * (ph + gap)
        d.rounded_rectangle([px, py, px + pw, py + ph], 12,
                            fill=(255, 255, 255), outline=(200, 195, 180), width=2)
        icon(d, px + 10, py + 10, pw - 20, 104)
        d.text((px + 16, py + 118), kicker, font=font(SANS_B, 21), fill=colour)
        hy = py + 142
        for line in headline:
            d.text((px + 16, hy), line, font=font(SERIF, 35), fill=INK)
            hy += 38
        d.text((px + 16, hy + 1), sub, font=font(SANS, 21), fill=GREY)

    # sports ticker
    ty = top + 3 * ph + 2 * gap + 12
    d.rectangle([margin, ty, W - margin, ty + 40], fill=INK)
    center_text(d, W / 2, ty + 6,
                "CHESS  ·  Gukesh draws Game 7 with Sindarov",
                font(SANS_B, 24), fill=(255, 255, 255))

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
