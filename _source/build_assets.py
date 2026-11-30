"""Rebuild the published images, fonts, icons, QR code and link-preview image.

Run from anywhere:  python3 _source/build_assets.py <path to the repository root>
Needs: Pillow, fonttools, brotli, segno  (pip install pillow fonttools brotli segno)

Masters live in _source/assets and are never published, because GitHub Pages
skips folders that start with an underscore. Outputs go to assets/ and the site root.
Replace a master (for example a sharper app screenshot or a 1024 px owl icon) and run this again.
"""
import io
import os
import shutil
import sys

from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import segno

repo = sys.argv[1]
assets = os.path.join(repo, "assets")
masters = os.path.join(repo, "_source", "assets")
os.makedirs(masters, exist_ok=True)

MASTER_FILES = [
    "family-reading.webp", "family-reading-small.webp", "story-night.webp", "story-night-small.webp",
    "house.webp", "family-desk.webp", "stories.webp", "playlist.webp", "sounds.webp",
    "book-twinkle.webp", "book-tiggy.webp", "book-windows.webp", "display.woff", "sans.woff", "owl.png",
    "owl-1024.png",
]
# Move originals out of the published folder (Jekyll does not publish underscore folders).
for name in MASTER_FILES:
    src = os.path.join(assets, name)
    if os.path.exists(src):
        shutil.move(src, os.path.join(masters, name))


def master(name):
    return os.path.join(masters, name)


def save_webp(im, name, quality, method=6):
    out = os.path.join(assets, name)
    im.save(out, "WEBP", quality=quality, method=method)
    return os.path.getsize(out)


def resized(im, width):
    if im.width == width:
        return im.copy()
    h = round(im.height * width / im.width)
    return im.resize((width, h), Image.LANCZOS)


report = []

# --- Illustrations -----------------------------------------------------------------
hero = Image.open(master("family-reading.webp")).convert("RGB")       # 1440x960
for w, q in [(800, 74), (1200, 72), (1440, 72)]:
    report.append((f"hero-fox-{w}.webp", save_webp(resized(hero, w), f"hero-fox-{w}.webp", q)))

# The three story scenes share one 4:3 frame, so each master is cropped to it first.
SCENES = {
    # name: (master, crop box, output widths with quality)
    "scene-desk": ("family-desk.webp", (0, 45, 900, 720), [(720, 76), (900, 74)]),          # 900x900 master
    "scene-away": ("story-night.webp", (75, 0, 1275, 900), [(720, 74), (1080, 72)]),        # 1350x900 master
    # The lamp sits at 61% across and 48.7% down this crop. site.css aims the glow there.
    "scene-nursery": ("house.webp", (55, 0, 943, 666), [(720, 74), (888, 72)]),             # 1000x667 master
}
for name, (src, box, sizes) in SCENES.items():
    scene = Image.open(master(src)).convert("RGB").crop(box)
    for w, q in sizes:
        report.append((f"{name}-{w}.webp", save_webp(resized(scene, w), f"{name}-{w}.webp", q)))

# --- Book covers (666x670 masters) ---------------------------------------------------
for key in ["twinkle", "tiggy", "windows"]:
    im = Image.open(master(f"book-{key}.webp")).convert("RGB")
    for w, q in [(320, 76), (480, 74), (640, 72)]:
        report.append((f"book-{key}-{w}.webp", save_webp(resized(im, w), f"book-{key}-{w}.webp", q)))

# --- Real app screens, cropped to the part each section talks about -----------------
screens = {
    "screen-playlist.webp": ("playlist.webp", (0, 96, 564, 722)),
    # The two controls the story points at, cut from the Stories screen.
    "ui-record.webp": ("stories.webp", (14, 1039, 550, 1130)),
    "ui-saved-readings.webp": ("stories.webp", (14, 921, 550, 1030)),
    "ui-play.webp": ("stories.webp", (96, 632, 468, 736)),
}
for out, (src, box) in screens.items():
    im = Image.open(master(src)).convert("RGB").crop(box)
    report.append((out, save_webp(im, out, 90)))

# --- App icon variants ---------------------------------------------------------------
# owl-1024.png is the app's own 1024 px icon. owl.png (128 px) is the older, smaller copy.
owl_master = "owl-1024.png" if os.path.exists(master("owl-1024.png")) else "owl.png"
owl_full = Image.open(master(owl_master)).convert("RGB")
owl = owl_full.resize((152, 152), Image.LANCZOS)                       # shown at 38 px, so 4x
report.append(("owl.webp", save_webp(owl, "owl.webp", 90)))
touch = owl_full.resize((180, 180), Image.LANCZOS)
touch.save(os.path.join(assets, "..", "apple-touch-icon.png"), "PNG", optimize=True)
report.append(("apple-touch-icon.png", os.path.getsize(os.path.join(repo, "apple-touch-icon.png"))))
ico_sizes = [(16, 16), (32, 32), (48, 48)]
owl_full.resize((256, 256), Image.LANCZOS).save(os.path.join(repo, "favicon.ico"), sizes=ico_sizes)
report.append(("favicon.ico", os.path.getsize(os.path.join(repo, "favicon.ico"))))

# --- Fonts: WOFF2, DM Sans limited to the weights the site uses ----------------------
# recalcTimestamp=False keeps the font's own date, so a rebuild gives the same bytes.
g = TTFont(master("display.woff"), recalcTimestamp=False)
g.flavor = "woff2"
g.save(os.path.join(assets, "gloock.woff2"))
report.append(("gloock.woff2", os.path.getsize(os.path.join(assets, "gloock.woff2"))))
d = instancer.instantiateVariableFont(TTFont(master("sans.woff"), recalcTimestamp=False), {"wght": (400, 700)})
d.flavor = "woff2"
d.save(os.path.join(assets, "dmsans.woff2"))
report.append(("dmsans.woff2", os.path.getsize(os.path.join(assets, "dmsans.woff2"))))

# --- QR code to the App Store listing (desktop hand-off) -----------------------------
qr = segno.make("https://apps.apple.com/app/id6760570046", error="m")
qr.save(os.path.join(assets, "qr-app-store.svg"), kind="svg", dark="#22203c", light=None,
        border=0, xmldecl=False, svgclass=None, lineclass=None, omitsize=True)
report.append(("qr-app-store.svg", os.path.getsize(os.path.join(assets, "qr-app-store.svg"))))

# --- Link preview image, 1200x630 JPEG -----------------------------------------------
NIGHT = (34, 32, 55)
CREAM = (255, 247, 232)
AMBER = (244, 200, 130)
og = Image.new("RGB", (1200, 630), NIGHT)
art = resized(hero, 1020)                                              # 1020x680
art = art.crop((0, 25, 1020, 655))                                    # 1020x630
og.paste(art, (1200 - 1020 + 60, 0))
# Fade the art's left edge into the night colour so the headline sits on flat colour.
fade = Image.new("L", (1200, 630), 0)
fd = ImageDraw.Draw(fade)
for x in range(1200):
    a = 255 if x < 330 else max(0, int(255 * (1 - (x - 330) / 300)))
    fd.line([(x, 0), (x, 630)], fill=a)
og.paste(Image.new("RGB", (1200, 630), NIGHT), (0, 0), fade)

ttf_path = "/tmp/gloock.ttf"
gt = TTFont(master("display.woff"))
gt.flavor = None
gt.save(ttf_path)
font = ImageFont.truetype(ttf_path, 104)
draw = ImageDraw.Draw(og)
draw.text((70, 196), "Bedtime in", font=font, fill=CREAM)
# "your voice." as a sheared layer, matching the synthesized italic on the site.
layer = Image.new("RGBA", (700, 170), (0, 0, 0, 0))
ImageDraw.Draw(layer).text((40, 10), "your voice.", font=font, fill=AMBER + (255,))
shear = 0.2
layer = layer.transform(layer.size, Image.AFFINE, (1, shear, -shear * 120, 0, 1, 0), Image.BICUBIC)
og.paste(layer, (30, 296), layer)
small = ImageFont.truetype(ttf_path, 40)
icon = owl_full.resize((60, 60), Image.LANCZOS)
mask = Image.new("L", (60, 60), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, 59, 59), radius=16, fill=255)
og.paste(icon, (70, 70), mask)
draw.text((146, 76), "Extra Eyes", font=small, fill=CREAM)
og.save(os.path.join(assets, "og-image.jpg"), "JPEG", quality=84, optimize=True, progressive=True)
report.append(("og-image.jpg", os.path.getsize(os.path.join(assets, "og-image.jpg"))))

total = 0
for name, size in report:
    total += size
    print(f"{size:>8}  {name}")
print(f"{total:>8}  total written")
