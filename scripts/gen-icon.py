#!/usr/bin/env python3
"""Generate app-icon.png (512x512) — the Linux counterpart of the
PowerShell block in .github/workflows/build.yml: a rounded yellow
tile with a dark "Na" in Arial Bold. Arial is not installed on
Linux, so Liberation Sans Bold (metric-compatible) is used."""
import os
from PIL import Image, ImageDraw, ImageFont

SIZE = 512
RADIUS = 110
BG = (245, 197, 24, 255)      # Sodium yellow
FG = (20, 22, 26, 255)        # near-black

img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rounded_rectangle([0, 0, SIZE - 1, SIZE - 1], radius=RADIUS, fill=BG)

candidates = [
    "/usr/share/fonts/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
]
font_path = next((p for p in candidates if os.path.exists(p)), None)
if not font_path:
    raise SystemExit("no bold sans font found")

font = ImageFont.truetype(font_path, 200)
text = "Na"
# Center on the glyph bounding box, not the line box (PIL's text
# anchor "mm" uses ascent/descent and sits visibly high for "Na").
bbox = d.textbbox((0, 0), text, font=font)
w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
d.text(((SIZE - w) / 2 - bbox[0], (SIZE - h) / 2 - bbox[1]), text, font=font, fill=FG)

img.save("app-icon.png")
print("wrote app-icon.png", img.size)
