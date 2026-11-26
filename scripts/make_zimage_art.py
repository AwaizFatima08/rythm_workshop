#!/usr/bin/env python3
"""Launcher icon sources and the Play feature graphic from the approved Z-Image art (v1.2.2).

Run:  ~/tools/venvs/rhythm/bin/python scripts/make_zimage_art.py   then  scripts/make_icons.py
Writes art/icon/icon_full.png, art/icon/icon_foreground.png, the adaptive background colour in
android/app/src/main/res/values/colors.xml, and store-assets/feature-graphic-1024x500.png
(needs Inkscape and the Andika font).
"""
import pathlib
import re
import subprocess

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
Z = ROOT / "assets" / "images" / "zimage"
ICON_RAW = Z / "20261126-1443-rhythm-workshop-icon-02_raw.png"
ICON_CUT = Z / "20261126-1443-rhythm-workshop-icon-02_cutout.png"
FEATURE = Z / "20261126-1447-rhythm-workshop-image-02_raw.png"
ICON_BG = "#FAD097"  # the peach behind the penguin in ICON_RAW

# --- icon --------------------------------------------------------------------------------------
(ROOT / "art" / "icon").mkdir(parents=True, exist_ok=True)
Image.open(ICON_RAW).convert("RGB").save(ROOT / "art" / "icon" / "icon_full.png")

# Adaptive foreground: the cutout's longest side fills 48 % of the 108 dp canvas, so even the music note stays
# inside the 66 dp safe circle on every launcher mask.
cut = Image.open(ICON_CUT).convert("RGBA")
cut = cut.crop(cut.getchannel("A").point(lambda a: 255 if a > 24 else 0).getbbox())
side = 1024
k = side * 0.48 / max(cut.size)
cut = cut.resize((round(cut.width * k), round(cut.height * k)), Image.LANCZOS)
fg = Image.new("RGBA", (side, side), (0, 0, 0, 0))
fg.alpha_composite(cut, ((side - cut.width) // 2, (side - cut.height) // 2))
fg.save(ROOT / "art" / "icon" / "icon_foreground.png")

colors = ROOT / "android" / "app" / "src" / "main" / "res" / "values" / "colors.xml"
colors.write_text(re.sub(r'(<color name="ic_launcher_background">)#[0-9A-Fa-f]{6}', rf"\g<1>{ICON_BG}",
                         colors.read_text()))

# --- feature graphic ---------------------------------------------------------------------------
# The painting's lower half (belt, bins, penguin, drumming monkey) with the title on the empty wall.
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1024" height="500" viewBox="0 0 1024 500">
<image xlink:href="{FEATURE.as_uri()}" x="0" y="-460" width="1024" height="1024"/>
<text x="44" y="94" font-family="Andika" font-weight="700" font-size="66" fill="#4A3728"
      stroke="#FFF4E0" stroke-width="14" paint-order="stroke" stroke-linejoin="round">Rhythm Workshop</text>
<text x="48" y="144" font-family="Andika" font-weight="700" font-size="30" fill="#1E5AA8"
      stroke="#FFF4E0" stroke-width="10" paint-order="stroke" stroke-linejoin="round">Sort toys to the beat</text>
</svg>'''
src = ROOT / "art" / "svg" / "feature-graphic.svg"
src.parent.mkdir(parents=True, exist_ok=True)
src.write_text(svg)
out = ROOT / "store-assets" / "feature-graphic-1024x500.png"
subprocess.run(["inkscape", str(src), "--export-type=png", f"--export-filename={out}",
                "--export-background=#FFF4E0", "--export-background-opacity=1"], check=True, capture_output=True)
Image.open(out).convert("RGB").save(out)  # Play wants a feature graphic without alpha
print("icon sources, colors.xml and feature graphic written")
