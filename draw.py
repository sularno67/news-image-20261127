#!/usr/bin/env python3
"""Draw the front page for Friday 27 November 2026 and save entry.png.

Run locally (PIL available here); the submitted program main.py only
copies the finished image, so the grader needs no fonts or PIL.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 243, 232)
INK = (18, 18, 18)
RED = (163, 22, 33)
BLUE = (30, 58, 95)
GREY = (90, 86, 76)
RULE = (60, 58, 52)
TINT = (232, 226, 208)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning list of lines fitting pixel width."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, leading, color=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def kicker(draw, x, y, text, fnt, color=RED):
    draw.text((x, y), text, font=fnt, fill=color)
    return y + 22


img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

MX = 36                      # margin
CW = W - 2 * MX              # content width 952

# ---- outer frame ----
d.rectangle([14, 14, W - 15, H - 15], outline=RULE, width=2)

# ---- masthead ----
f_mast = font(SERIF_B, 80)
while d.textlength("THE WORLD IN ONE DAY", font=f_mast) > CW:
    f_mast = font(SERIF_B, f_mast.size - 1)
d.text((MX, 30), "THE WORLD IN ONE DAY", font=f_mast, fill=INK)
d.line([MX, 118, W - MX, 118], fill=RULE, width=3)
d.line([MX, 124, W - MX, 124], fill=RULE, width=1)

f_date = font(SERIF_B, 30)
d.text((MX, 134), "FRIDAY 27 NOVEMBER 2026", font=f_date, fill=RED)
f_ed = font(SANS, 17)
d.text((W - MX - d.textlength("ONE DAY'S NEWS  •  ONE PAGE", font=f_ed), 140),
       "ONE DAY'S NEWS  •  ONE PAGE", font=f_ed, fill=GREY)
d.line([MX, 176, W - MX, 176], fill=RULE, width=2)

# ================= LEAD STORY =================
y = 192
f_kick = font(SANS_B, 17)
y = kicker(d, MX, y, "MIDDLE EAST  —  LEAD STORY", f_kick)
f_lead = font(SERIF_B, 40)
y = para(d, MX, y + 2, "Drones kill two Italians in Kuwait;", f_lead, CW, 46)
y = para(d, MX, y, "blame falls on Iran as region braces", f_lead, CW, 46)
f_body = font(SANS, 19)
y = para(d, MX, y + 8,
         "Two Italian defence technicians working for Rheinmetall Italia "
         "were killed when drones struck an air-defence station in Kuwait. "
         "Kuwait and Italy blame Iran; Tehran denies any role.",
         f_body, CW, 26)

# ---- lead illustration: night skyline, smoke plume, drones ----
iy = 388
d.rectangle([MX, iy, W - MX, iy + 96], fill=(24, 34, 54))
# stars
for sx, sy in [(90, 404), (180, 416), (300, 400), (520, 410), (700, 398),
               (820, 414), (900, 402), (420, 420), (640, 420)]:
    d.ellipse([sx, sy, sx + 3, sy + 3], fill=(240, 235, 210))
# skyline
for bx, bw, bh in [(36, 90, 38), (126, 60, 58), (186, 110, 32), (296, 70, 50),
                   (366, 95, 36), (700, 80, 54), (780, 110, 34), (890, 98, 48)]:
    d.rectangle([bx, iy + 96 - bh, bx + bw, iy + 96], fill=(8, 12, 22))
    for wy in range(iy + 96 - bh + 8, iy + 90, 15):
        for wx in range(bx + 8, bx + bw - 8, 18):
            d.rectangle([wx, wy, wx + 6, wy + 7], fill=(250, 200, 90))
# smoke plume
for cx, cy, r in [(560, 452, 22), (575, 432, 26), (592, 412, 22),
                  (608, 396, 16), (624, 416, 18), (600, 448, 20)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 116, 108))
d.ellipse([560 - 11, 452 - 11, 560 + 11, 452 + 11], fill=(230, 110, 40))
d.ellipse([565 - 5, 457 - 5, 565 + 5, 457 + 5], fill=(250, 190, 60))
# drones
for dx, dy in [(240, 406), (330, 422), (760, 408)]:
    d.line([dx - 14, dy, dx + 14, dy], fill=(220, 220, 220), width=3)
    d.line([dx, dy - 5, dx, dy + 5], fill=(220, 220, 220), width=3)
    d.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=(220, 220, 220))

d.line([MX, 500, W - MX, 500], fill=RULE, width=2)

# ================= GRID: 4 stories, 2 x 2 =================
f_h = font(SERIF_B, 24)
f_b = font(SANS, 16)
COL_W = (CW - 24) // 2
stories = [
    ("UKRAINE", "Zelenskyy warns of a new Russian mass strike",
     "Kyiv says Moscow is preparing another mass attack on its energy grid "
     "after overnight missiles wounded seven. Trump says he pressed Putin "
     "to pull back.", "bolt"),
    ("UNITED STATES", "Thanksgiving storm cuts power to nearly a million",
     "High winds and heavy rain left homes and businesses dark across the "
     "eastern US and forced the rare postponement of New York's Macy's "
     "Thanksgiving Day Parade.", "storm"),
    ("EUROPE", "De Cos chosen as the next ECB president",
     "European leaders pick Spain's Pablo Hernandez de Cos to lead the "
     "European Central Bank, as EU budget talks stall over Ukraine aid.", "bank"),
    ("AFRICA", "Niger attack kills 13; Ebola passes 12,000",
     "Gunmen hit a National Guard compound in Sanam, near the Mali border. "
     "In Congo, Ebola cases reach 12,021 as fighting disrupts aid.", "shield"),
]
gx0, gy0 = MX, 516
for i, (kick, head, body, icon) in enumerate(stories):
    x = gx0 + (i % 2) * (COL_W + 24)
    y = gy0 + (i // 2) * 172
    # icon box
    d.rectangle([x, y, x + 64, y + 64], fill=TINT, outline=RULE, width=1)
    if icon == "bolt":
        d.polygon([(x + 38, y + 8), (x + 20, y + 38), (x + 32, y + 38),
                   (x + 26, y + 56), (x + 46, y + 26), (x + 34, y + 26)],
                  fill=(230, 160, 30))
    elif icon == "storm":
        d.ellipse([x + 12, y + 16, x + 38, y + 36], fill=(90, 110, 140))
        d.ellipse([x + 26, y + 12, x + 52, y + 34], fill=(70, 90, 120))
        for lx in (18, 30, 42):
            d.line([x + lx, y + 42, x + lx - 5, y + 54], fill=BLUE, width=3)
    elif icon == "bank":
        d.polygon([(x + 10, y + 26), (x + 32, y + 12), (x + 54, y + 26)],
                  fill=BLUE)
        for cx in (16, 26, 36, 46):
            d.rectangle([x + cx, y + 30, x + cx + 4, y + 48], fill=BLUE)
        d.rectangle([x + 10, y + 50, x + 54, y + 55], fill=BLUE)
    else:  # shield
        d.polygon([(x + 32, y + 10), (x + 52, y + 18), (x + 52, y + 34),
                   (x + 32, y + 54), (x + 12, y + 34), (x + 12, y + 18)],
                  fill=RED)
        d.text((x + 26, y + 24), "13", font=font(SANS_B, 16), fill=CREAM)
    tx = x + 76
    kicker(d, tx, y + 2, kick, font(SANS_B, 15))
    hy = y + 24
    for ln in wrap(d, head, f_h, COL_W - 76):
        d.text((tx, hy), ln, font=f_h, fill=INK)
        hy += 29
    para(d, tx, hy + 2, body, f_b, COL_W - 76, 21)

d.line([MX, 868, W - MX, 868], fill=RULE, width=2)

# ================= PACIFIC STRIP =================
y = 880
kicker(d, MX, y, "PACIFIC", f_kick)
f_nz = font(SERIF_B, 24)
d.text((MX + 108, y - 2), "New Zealand coalition falls one seat short",
       font=f_nz, fill=INK)
para(d, MX, y + 30,
     "Final results: 65 of 130 seats — the coalition needs the centrist "
     "Opportunity party to govern.",
     font(SANS, 16), CW, 20)
d.line([MX, 936, W - MX, 936], fill=RULE, width=2)

# ================= TICKER =================
y = 944
d.text((MX, y), "ALSO TODAY:", font=font(SANS_B, 15), fill=RED)
para(d, MX + 118, y,
     "Sanofi seals a $41bn Insmed buyout  •  AFP takes its platform offline "
     "after a cyberattack  •  Hasina plans a 16 Dec return to Bangladesh  •  "
     "Argentina bars its central bank from printing money",
     font(SANS, 15), CW - 118, 19)

# ---- footer ----
f_src = font(SANS, 12)
d.text((MX, 992), "Sources: Reuters  •  Daily Summary of World  •  10 Things Global News  —  all stories first reported 27 Nov 2026",
       font=f_src, fill=GREY)

img.save("entry.png", format="PNG", optimize=True)
print("saved entry.png", img.size)
