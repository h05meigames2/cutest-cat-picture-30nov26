#!/usr/bin/env python3
"""Generate entry.png: a cute cartoon cat, drawn entirely with PIL.

No downloaded images, no network. Everything is vector shapes drawn
in code: soft pastel background, a fluffy cream cat with big sparkly
eyes, pink inner ears, a red bow, and a ball of yarn.
"""
from PIL import Image, ImageDraw, ImageFilter

W, H = 1024, 1024
img = Image.new("RGB", (W, H), (255, 236, 239))
d = ImageDraw.Draw(img, "RGBA")

# ---- background: soft radial glow + polka dots + hearts ----
cx, cy = W // 2, H // 2
for r in range(520, 0, -4):
    t = r / 520.0
    col = (
        int(255 - 18 * (1 - t)),
        int(236 - 30 * (1 - t)),
        int(239 - 18 * (1 - t)),
    )
    d.ellipse([cx - r, cy - r - 40, cx + r, cy + r - 40], fill=col)

def heart(draw, x, y, s, fill):
    draw.ellipse([x - s, y - s * 0.7, x, y + s * 0.2], fill=fill)
    draw.ellipse([x, y - s * 0.7, x + s, y + s * 0.2], fill=fill)
    draw.polygon([(x - s, y), (x + s, y), (x, y + s * 1.1)], fill=fill)

for (x, y, s) in [(110, 130, 26), (900, 110, 22), (930, 830, 28),
                  (95, 850, 24), (830, 180, 16), (170, 760, 16),
                  (760, 900, 18), (300, 90, 14), (620, 940, 15)]:
    heart(d, x, y, s, (255, 182, 193, 160))

for (x, y, r) in [(180, 300, 10), (850, 420, 12), (140, 560, 9),
                  (880, 620, 10), (420, 130, 8), (660, 90, 9),
                  (940, 300, 8), (90, 420, 8), (560, 930, 9)]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 140))

# ---- yarn ball (bottom right) ----
bx, by, br = 800, 830, 95
d.ellipse([bx - br, by - br, bx + br, by + br], fill=(255, 107, 139))
d.ellipse([bx - br, by - br, bx + br, by + br], outline=(214, 48, 96), width=5)
for k in range(-2, 3):
    yy = by + k * 32
    d.arc([bx - br + 12, yy - 14, bx + br - 12, yy + 46], 200, 340,
          fill=(255, 190, 205), width=7)
for k in range(-2, 3):
    xx = bx + k * 32
    d.arc([xx - 14, by - br + 12, xx + 46, by + br - 12], 250, 30,
          fill=(255, 190, 205), width=7)
# loose yarn strand curling toward the cat
d.line([(bx - 70, by - 60), (700, 720), (620, 760), (560, 800)],
       fill=(255, 107, 139), width=9, joint="curve")
d.ellipse([540, 788, 566, 814], fill=(255, 107, 139))

# ---- cat body (sitting, fluffy cream) ----
body_c = (255, 244, 220)
body_o = (232, 190, 150)
d.ellipse([300, 620, 724, 940], fill=body_c, outline=body_o, width=5)   # body
d.ellipse([352, 540, 672, 760], fill=body_c, outline=body_o, width=5)   # chest
# tail curling up on the left
d.line([(330, 880), (210, 860), (150, 760), (170, 660)],
       fill=body_c, width=64, joint="curve")
d.line([(330, 880), (210, 860), (150, 760), (170, 660)],
       fill=body_o, width=64, joint="curve")
d.line([(330, 880), (210, 860), (150, 760), (170, 660)],
       fill=body_c, width=54, joint="curve")
d.ellipse([140, 620, 210, 690], fill=body_c, outline=body_o, width=5)
# front paws
d.ellipse([392, 830, 492, 930], fill=body_c, outline=body_o, width=5)
d.ellipse([532, 830, 632, 930], fill=body_c, outline=body_o, width=5)
d.line([(442, 852), (442, 912)], fill=body_o, width=4)
d.line([(582, 852), (582, 912)], fill=body_o, width=4)
# belly patch
d.ellipse([430, 700, 594, 880], fill=(255, 252, 245))

# ---- head ----
hx, hy = 512, 430
d.ellipse([hx - 205, hy - 185, hx + 205, hy + 185], fill=body_c,
          outline=body_o, width=5)
# ears
d.polygon([(hx - 185, hy - 110), (hx - 210, hy - 300), (hx - 40, hy - 170)],
          fill=body_c, outline=body_o)
d.polygon([(hx + 185, hy - 110), (hx + 210, hy - 300), (hx + 40, hy - 170)],
          fill=body_c, outline=body_o)
d.polygon([(hx - 165, hy - 125), (hx - 185, hy - 255), (hx - 70, hy - 165)],
          fill=(255, 170, 190))
d.polygon([(hx + 165, hy - 125), (hx + 185, hy - 255), (hx + 70, hy - 165)],
          fill=(255, 170, 190))
# cheek fluff tufts
for sx in (-1, 1):
    d.polygon([(hx + sx * 205, hy + 40), (hx + sx * 245, hy + 90),
               (hx + sx * 205, hy + 110)], fill=body_c, outline=body_o)
# forehead stripes
for i, xoff in enumerate((-70, 0, 70)):
    d.rounded_rectangle([hx + xoff - 14, hy - 175, hx + xoff + 14, hy - 105],
                        radius=12, fill=(255, 200, 140))

# ---- eyes: big, sparkly ----
def eye(ex, ey):
    d.ellipse([ex - 52, ey - 62, ex + 52, ey + 62], fill=(255, 255, 255),
              outline=(120, 90, 70), width=4)
    d.ellipse([ex - 38, ey - 46, ex + 38, ey + 46], fill=(74, 58, 90))
    d.ellipse([ex - 26, ey - 32, ex + 26, ey + 32], fill=(30, 22, 40))
    d.ellipse([ex - 22, ey - 38, ex + 2, ey - 14], fill=(255, 255, 255))
    d.ellipse([ex + 10, ey + 8, ex + 24, ey + 22], fill=(255, 255, 255, 220))

eye(hx - 95, hy - 10)
eye(hx + 95, hy - 10)
# happy eyelashes
for sx in (-1, 1):
    ex = hx + sx * 95
    d.arc([ex - 52, hy - 72, ex + 52, hy + 20], 200, 340, fill=(120, 90, 70), width=5)
    d.line([(ex - 48, hy - 58), (ex - 66, hy - 78)], fill=(120, 90, 70), width=5)
    d.line([(ex + 48, hy - 58), (ex + 66, hy - 78)], fill=(120, 90, 70), width=5)

# blush
d.ellipse([hx - 175, hy + 55, hx - 105, hy + 95], fill=(255, 150, 170, 170))
d.ellipse([hx + 105, hy + 55, hx + 175, hy + 95], fill=(255, 150, 170, 170))

# nose + mouth (happy "w" mouth)
d.polygon([(hx - 26, hy + 62), (hx + 26, hy + 62), (hx, hy + 92)],
          fill=(255, 120, 150), outline=(214, 90, 120))
d.arc([hx - 55, hy + 88, hx, hy + 140], 0, 180, fill=(150, 100, 80), width=5)
d.arc([hx, hy + 88, hx + 55, hy + 140], 0, 180, fill=(150, 100, 80), width=5)
# tiny tongue
d.rounded_rectangle([hx - 18, hy + 118, hx + 18, hy + 152], radius=16,
                    fill=(255, 150, 175), outline=(214, 90, 120))

# whiskers
for sx in (-1, 1):
    for dy, tilt in ((-30, -18), (0, 0), (30, 18)):
        x0 = hx + sx * 170
        y0 = hy + 60 + dy
        d.line([(x0, y0), (x0 + sx * 95, y0 + tilt)], fill=(180, 150, 120), width=4)

# ---- red bow on right ear ----
bow_x, bow_y = hx + 165, hy - 215
d.polygon([(bow_x, bow_y), (bow_x - 62, bow_y - 42), (bow_x - 62, bow_y + 42)],
          fill=(230, 60, 90), outline=(180, 30, 60))
d.polygon([(bow_x, bow_y), (bow_x + 62, bow_y - 42), (bow_x + 62, bow_y + 42)],
          fill=(230, 60, 90), outline=(180, 30, 60))
d.ellipse([bow_x - 20, bow_y - 20, bow_x + 20, bow_y + 20],
          fill=(200, 40, 70), outline=(180, 30, 60), width=3)

# ---- soft shadow under cat ----
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shadow)
sd.ellipse([300, 905, 760, 960], fill=(200, 120, 140, 70))
shadow = shadow.filter(ImageFilter.GaussianBlur(8))
img = Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
