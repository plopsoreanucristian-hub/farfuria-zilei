"""Generează icoanele Android (normale, rotunde și adaptive) pentru Farfuria."""
import os, sys
from PIL import Image, ImageDraw
RES = sys.argv[1]  # android/app/src/main/res
RED, YEL, WHITE = (200, 55, 45, 255), (242, 182, 50, 255), (255, 255, 255, 255)
def plate(sz, scale, bg):
    im = Image.new("RGBA", (sz, sz), bg); d = ImageDraw.Draw(im)
    c = sz / 2; R = sz * 0.34 * scale; w = sz * 0.09 * scale
    box = [c - R - w / 2, c - R - w / 2, c + R + w / 2, c + R + w / 2]
    inner = [c - R + w / 2, c - R + w / 2, c + R - w / 2, c + R - w / 2]
    d.ellipse(box, fill=WHITE); d.pieslice(box, -90, 40, fill=YEL); d.ellipse(inner, fill=RED if bg[3] else (0, 0, 0, 0))
    r2 = R * 0.45; d.ellipse([c - r2, c - r2, c + r2, c + r2], fill=WHITE)
    return im
dens = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
for name, f in dens.items():
    folder = os.path.join(RES, "mipmap-" + name); os.makedirs(folder, exist_ok=True)
    s = int(48 * f); plate(s, 1, RED).save(os.path.join(folder, "ic_launcher.png"))
    rnd = plate(s, 0.9, RED); mask = Image.new("L", (s, s), 0); ImageDraw.Draw(mask).ellipse([0, 0, s, s], fill=255)
    out = Image.new("RGBA", (s, s), (0, 0, 0, 0)); out.paste(rnd, (0, 0), mask); out.save(os.path.join(folder, "ic_launcher_round.png"))
    fs = int(108 * f); fg = Image.new("RGBA", (fs, fs), (0, 0, 0, 0)); p = plate(fs, 0.62, (0, 0, 0, 0))
    fg.alpha_composite(p); fg.save(os.path.join(folder, "ic_launcher_foreground.png"))
vals = os.path.join(RES, "values"); os.makedirs(vals, exist_ok=True)
open(os.path.join(vals, "ic_launcher_background.xml"), "w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#C8372D</color>\n</resources>\n')
print("icoane gata")
