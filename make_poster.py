#!/usr/bin/env python3
"""Doppio poster for make.fun bounty u-tarekujjaman-...-3ed42401.
Built in-session with PIL. Official logo rendered verbatim from the
brief's SVG via cairosvg (Outfit 700 from Google Fonts), unaltered,
unstretched, on a light background so no recolour is needed.
Only facts from the brief are used. No MCP mention (not free)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 675
CREAM = (247, 242, 233)
PURPLE = (59, 44, 86)
CORAL = (240, 102, 74)
PEACH = (244, 164, 126)
MUTED = (107, 91, 133)
WHITE = (255, 255, 255)

F = "/tmp/doppio/fonts/Outfit-{}.ttf"
f800 = lambda s: ImageFont.truetype(F.format(800), s)
f700 = lambda s: ImageFont.truetype(F.format(700), s)
f600 = lambda s: ImageFont.truetype(F.format(600), s)
f400 = lambda s: ImageFont.truetype(F.format(400), s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img, "RGBA")

# --- decorative echo of the logo: soft overlapping circles, top right ---
d.ellipse([1010, -140, 1330, 180], fill=(59, 44, 86, 18))
d.ellipse([1080, -60, 1300, 160], fill=(240, 102, 74, 26))
d.ellipse([980, 560, 1120, 700], fill=(240, 102, 74, 14))

# --- abstract soundwave bars, right side (audio -> notes, no invented speech) ---
import random
random.seed(7)
x = 935
while x < 1140:
    hgt = random.choice([22, 34, 48, 60, 44, 28])
    col = CORAL if random.random() < 0.35 else PURPLE
    d.rounded_rectangle([x, 232 - hgt // 2, x + 10, 232 + hgt // 2],
                        radius=5, fill=col + (200,))
    x += 22

# --- official logo, rendered verbatim from the brief SVG, unaltered ---
logo = Image.open("/tmp/doppio/logo.png").convert("RGBA")
logo_w = 400
logo_h = int(logo_w * logo.height / logo.width)
logo = logo.resize((logo_w, logo_h), Image.LANCZOS)
img.paste(logo, (64, 46), logo)

# --- headline ---
y = 205
d.text((64, y), "You talk.", font=f800(76), fill=PURPLE)
d.text((64, y + 82), "Doppio takes the", font=f800(76), fill=PURPLE)
# "notes." in coral, measured after the prefix
prefix = "Doppio takes the "
tw = d.textlength(prefix, font=f800(76))
d.text((64 + tw, y + 82), "notes.", font=f800(76), fill=CORAL)

# --- subline ---
d.text((66, 392), "AI note taker for meetings, classes & calls.",
       font=f600(31), fill=MUTED)

# --- fact rows with coral dots ---
facts = [
    "60+ languages \u2014 even Bangla + English mid-sentence",
    "No bot joins your call",
    "Audio never stored",
]
y = 452
for fact in facts:
    d.ellipse([68, y + 9, 84, y + 25], fill=CORAL)
    d.text((100, y), fact, font=f600(27), fill=PURPLE)
    y += 44

# --- bottom band ---
d.rectangle([0, 583, W, H], fill=PURPLE)
d.text((64, 600), "Summary + action items right after  \u2022  Speaker labels",
       font=f600(22), fill=(243, 238, 233))
d.text((64, 632), "Ask Doppio with timestamped answers  \u2022  Free: 2 hours a month, no card.",
       font=f400(20), fill=(200, 190, 215))
# CTA pill, right side of band
cta = "Try free: heydoppio.com"
cw = d.textlength(cta, font=f700(24))
px0, py0, px1, py1 = 1180 - int(cw) - 72, 608, 1180 - 40, 652
d.rounded_rectangle([px0, py0, px1, py1], radius=22, fill=CORAL)
d.text((px0 + 36, py0 + 9), cta, font=f700(24), fill=WHITE)

out = "/home/hatch/workspace/makefun/new-2026-11-28/doppio-poster.png"
img.save(out, "PNG")
print("saved", out, img.size)
