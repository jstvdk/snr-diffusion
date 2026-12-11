"""Seminar deck, revision 4 (2026-12-07): two new equation images and the annotated IC 443 / W44 SED.

The guide lines on the SED are drawn BY EYE along the published pi0-decay model curves
(Ackermann+ 2013, as reproduced in Vink 2020 Fig. 12.19). They are for orientation only, not a fit.
Axis calibration: tick marks detected in the crop (1e8..1e12 eV at x = 257, 411, 564, 718, 872 px in panel A;
1e10 eV at x = 1535 px in panel B; 1e-11 and 1e-12 at y = 316, 497 px in both panels).
Run:  /Users/vdk/miniforge3/bin/python -I scripts/seminar_slides_figures_v4.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "..", "figures", "seminar_2026-12-08")
OUT = os.path.join(FIG, "v4")
EXT = os.path.join(FIG, "external")
os.makedirs(OUT, exist_ok=True)
INK = "#16202F"
plt.rcParams.update({"mathtext.fontset": "cm", "text.color": INK})

EQS = {
    "eq_mfp": r"$D\simeq\frac{1}{3}\,\lambda\,c$",
    "eq_spread": r"$\ell_{\rm diff}\simeq\sqrt{4\,D\,t}$",
    "eq_agepeak": r"$E_{\rm age}\propto u^{2}t\;\propto\;t\;\;({\rm free\ exp.})\;\;\rightarrow\;\;t^{-1/5}\;\;({\rm Sedov})$",
}


def render_eqs():
    for name, tex in EQS.items():
        fig = plt.figure(figsize=(0.01, 0.01))
        fig.text(0, 0, tex, fontsize=30, color=INK)
        fig.savefig(os.path.join(OUT, name + ".png"), dpi=200, bbox_inches="tight", pad_inches=0.06, transparent=True)
        plt.close(fig)


# ---- annotated SED
PXDEC = 153.75
X_A = lambda lg: 257 + PXDEC * (lg - 8)          # panel A (IC 443)
X_B = lambda lg: 1535 + PXDEC * (lg - 10)        # panel B (W44)
Y = lambda lf: 316 - 181 * (lf + 11)
# (panel x-map, low line (lgE0, lgF0, slope, lgE range), high line (...), label)
PANELS = [
    (X_A, (9.0, -9.94, -0.20, (8.7, 11.1)), (11.0, -10.80, -1.09, (9.9, 12.25)), "IC 443: ≈ 30 GeV, mild", (360, 300)),
    (X_B, (9.0, -9.82, -0.05, (8.4, 10.2)), (10.0, -10.49, -1.20, (9.1, 11.0)), "W44: ≈ 3 GeV, sharp", (1580, 200)),
]
ORANGE = (201, 87, 31)


def dashed(d, p0, p1, col, w=5, on=18, off=12):
    (x0, y0), (x1, y1) = p0, p1
    L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    n = int(L // (on + off)) + 1
    for i in range(n):
        a, b = i * (on + off) / L, min(1, (i * (on + off) + on) / L)
        d.line([x0 + a * (x1 - x0), y0 + a * (y1 - y0), x0 + b * (x1 - x0), y0 + b * (y1 - y0)], fill=col, width=w)


def sed():
    im = Image.open(os.path.join(EXT, "pub_W44_IC443_sed_vink12-19.png")).convert("RGB")
    d = ImageDraw.Draw(im)
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 30)
    except OSError:
        font = ImageFont.load_default()
    for X, lo, hi, lab, (lx, ly) in PANELS:
        segs = []
        for (e0, f0, m, (ea, eb)) in (lo, hi):
            F = lambda e: f0 + m * (e - e0)
            segs.append((e0, f0, m))
            dashed(d, (X(ea), Y(F(ea))), (X(eb), Y(F(eb))), (22, 32, 47))
        (e1, f1, m1), (e2, f2, m2) = segs
        eb = (f2 - m2 * e2 - f1 + m1 * e1) / (m1 - m2)
        fb = f1 + m1 * (eb - e1)
        xb, yb = X(eb), Y(fb)
        d.ellipse([xb - 13, yb - 13, xb + 13, yb + 13], outline=ORANGE, width=6)
        tw = d.textlength(lab, font=font)
        tx, ty = lx + tw / 2, ly
        d.line([tx, ty, xb + (tx - xb) * 18 / max(1, ((tx - xb) ** 2 + (ty - yb) ** 2) ** 0.5),
                yb + (ty - yb) * 18 / max(1, ((tx - xb) ** 2 + (ty - yb) ** 2) ** 0.5)], fill=ORANGE, width=4)
        d.rectangle([lx - 8, ly - 4, lx + tw + 8, ly + 38], fill=(255, 255, 255), outline=ORANGE, width=3)
        d.text((lx, ly), lab, fill=ORANGE, font=font)
        print(lab, "break at lgE =", round(eb, 2), "->", round(10 ** eb / 1e9, 1), "GeV")
    im.save(os.path.join(EXT, "pub_W44_IC443_sed_vink12-19_break.png"))


if __name__ == "__main__":
    render_eqs()
    sed()


# ---- bridge slide: where is the gas? (schematic, added 2026-12-08)
def fig_gas_map():
    from matplotlib.patches import Circle, Wedge, Rectangle, FancyArrowPatch
    BLUE, OR, GR, MUT = "#2A62A0", "#E3984A", "#2A7A61", "#4A5568"
    fig, axs = plt.subplots(1, 4, figsize=(16, 4.4))
    titles = [("Gas far away", "Gabici+ 2009", r"break $\rightarrow D\,t/d^{2}$"),
              ("Gas as a wall", "Ohira+ 2011", r"main break $\rightarrow$ cavity size"),
              ("Shock touches gas", "the physics of the wall: damping", r"break $\rightarrow$ contact time"),
              ("Surrounding gas", "Celli+ 2019", r"break $\rightarrow$ age (today's $p_{\max}$)")]
    for k, ax in enumerate(axs):
        ax.set_xlim(-5, 5); ax.set_ylim(-3.2, 3.2); ax.set_aspect("equal"); ax.axis("off")
        R = 1.3
        if k == 0:
            cx = -2.6
            ax.add_patch(Circle((3.0, 0), 1.6, color=GR, alpha=0.35, lw=0))
            ax.add_patch(FancyArrowPatch((cx + R + 0.2, 0), (1.3, 0), arrowstyle="<->", mutation_scale=18, color=MUT, lw=1.6))
            ax.text((cx + R + 1.3) / 2, 0.35, "$d$", ha="center", fontsize=22, color=MUT)
        elif k == 1:
            cx = 0
            ax.add_patch(Circle((0, 0), 2.6, fill=False, ec=GR, lw=14, alpha=0.6))
            ax.add_patch(Circle((0, 0), 2.2, fill=False, ec=MUT, lw=1.4, ls="--"))
        elif k == 2:
            cx = -0.6
            ax.add_patch(Rectangle((cx + R, -2.5), 4, 5, color=GR, alpha=0.35, lw=0))
            ax.plot([cx + R], [0], "o", ms=12, mfc="none", mec="#A9461A", mew=3)
        else:
            cx = 0
            ax.add_patch(Circle((0, 0), R + 0.05, color=GR, alpha=0.30, lw=0))
            for a in np.linspace(0, 2 * np.pi, 9)[:-1]:
                ax.add_patch(FancyArrowPatch((1.6 * np.cos(a), 1.6 * np.sin(a)), (2.4 * np.cos(a), 2.4 * np.sin(a)),
                                             arrowstyle="->", mutation_scale=12, color=OR, lw=1.6))
        if k != 3:
            ax.add_patch(Circle((cx, 0), R, color=OR, alpha=0.55, lw=0))
        ax.add_patch(Circle((cx, 0), R, fill=False, ec=BLUE, lw=3.5))
        t, m, b = titles[k]
        ax.set_title(t + "\n", fontsize=20, color=INK, fontweight="bold", pad=0)
        ax.text(0, 3.05, m, ha="center", fontsize=16, color=MUT)
        ax.text(0, -4.1, b, ha="center", fontsize=19, color="#A9461A")
    fig.subplots_adjust(left=0.01, right=0.99, top=0.84, bottom=0.12, wspace=0.08)
    fig.savefig(os.path.join(OUT, "fig_gas_map.png"), dpi=150, transparent=True)
    plt.close(fig)


if __name__ == "__main__":
    import numpy as np
    fig_gas_map()


# ---- cover background: Cas A (ESA/Webb weic2330a, DS-020, CC BY 4.0), faded into the deck's dark colour on the left
def cover_bg():
    import numpy as np
    src = os.path.join(HERE, "..", "data", "raw", "esawebb_casA_2026-12-08", "weic2330a_wallpaper2.jpg")
    W, H = 1920, 1080
    im = Image.open(src).convert("RGB")
    s = H / im.height
    im = im.resize((round(im.width * s), H), Image.LANCZOS)      # 1350 x 1080
    canvas = Image.new("RGB", (W, H), (18, 26, 43))               # --dark #121A2B
    x0 = W - im.width
    canvas.paste(im, (x0, 0))
    a = np.asarray(canvas).astype(float)
    xs = np.arange(W)[None, :, None]
    # darkness: 1 up to the image edge (no seam), falls to 0.15 at x = 1350, stays 0.15 to the right
    dark = np.clip(1 - (xs - (x0 + 20)) / (1350 - (x0 + 20)), 0, 1) ** 1.3 * 0.85 + 0.15
    ys = np.arange(H)[:, None, None]
    dark = np.maximum(dark, np.clip((ys - 880) / 200, 0, 1) * 0.55)   # darker strip at the bottom for the byline
    bg = np.array([18, 26, 43], float)[None, None, :]
    out = a * (1 - dark) + bg * dark
    Image.fromarray(out.clip(0, 255).astype("uint8")).save(os.path.join(OUT, "cover_casA.jpg"), quality=90)


if __name__ == "__main__":
    cover_bg()
