"""Four Ohira+ 2011 fits (W51C, W28, W44, IC 443) with the gamma-ray break region marked (2026-12-07).
Frame edges are detected from the crops; x axis is log energy between the known axis limits.
Break energies are approximate (where the data/model visibly steepen), for orientation only.
Run: /Users/vdk/miniforge3/bin/python -I scripts/seminar_breaks_real.py
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
EXT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", "seminar_2026-12-08", "external")
PANELS = [  # file, name, axis max (MeV), approximate gamma-ray break (MeV)
    ("pub_o11_fig1_W51C.png", "W51C", 2e6, 2e3),
    ("pub_o11_fig2_W28.png", "W28 north", 1e7, 6e2),
    ("pub_o11_fig3_W44.png", "W44", 1e8, 2e3),
    ("pub_o11_fig4_IC443.png", "IC 443", 3e6, 5e3),
]


def frame(a):
    dark = a < 90
    cols = np.where(dark.sum(0) > 0.6 * a.shape[0] * 0.75)[0]
    rows = np.where(dark.sum(1) > 0.5 * a.shape[1] * 0.75)[0]
    return cols.min(), cols.max(), rows.min(), rows.max()


for f, name, emax, ebr in PANELS:
    im = Image.open(os.path.join(EXT, f)).convert("RGB")
    a = np.asarray(im.convert("L")).astype(float)
    x0, x1, y0, y1 = frame(a)
    xb = x0 + (np.log10(ebr) - 2) / (np.log10(emax) - 2) * (x1 - x0)
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rectangle([xb - 40, y0 + 2, xb + 40, y1 - 2], fill=(201, 87, 31, 45))
    for y in range(int(y0), int(y1), 24):
        d.line([xb, y, xb, min(y + 12, y1)], fill=(201, 87, 31, 255), width=4)
    out = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    d2 = ImageDraw.Draw(out)
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 52)
    except OSError:
        font = ImageFont.load_default()
    d2.text((x0 + 40, y1 - 90), name, fill=(22, 32, 47), font=font)
    d2.text((xb + 50, y0 + 330), "break", fill=(201, 87, 31), font=font)
    out.save(os.path.join(EXT, f.replace(".png", "_break.png")))
    print(f, "frame", x0, x1, y0, y1, "break x", round(xb))
