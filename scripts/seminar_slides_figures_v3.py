"""Seminar deck, revision 2/3 (leaky box: Milky Way backdrop, ESO/S. Brunier, DS-019) (2026-12-07): stepped figures for the leaky-box story slide.

Five images with identical size and an opaque slide-coloured background, so they can be stacked as click steps.
Schematic only. Run: /Users/vdk/miniforge3/bin/python -I scripts/seminar_slides_figures_v3.py
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", "seminar_2026-12-08", "v2")
INK, GREY, BLUE, ORANGE = "#16202F", "#7C8596", "#2A62A0", "#C9571F"
BG = "#F4F1EA"
MW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "raw", "eso_milkyway", "eso0932a_screen.jpg")
plt.rcParams.update({"font.size": 18, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK,
                     "ytick.color": INK, "text.color": INK, "mathtext.fontset": "cm",
                     "axes.spines.top": False, "axes.spines.right": False})


def canvas():
    fig = plt.figure(figsize=(9, 6), facecolor=BG)
    return fig


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=200, facecolor=BG)
    plt.close(fig)


def box(ax, balance=False):
    ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 6.6)
    bx = FancyBboxPatch((1.3, 1.4), 7.4, 3.3, boxstyle="round,pad=0.1,rounding_size=0.6", fc="#0E1626", ec=BLUE, lw=2)
    ax.add_patch(bx)
    mw = plt.imread(MW)
    h, w = mw.shape[:2]
    band = mw[int(h * 0.30):int(h * 0.70), :]  # the Galactic plane strip of the 360-degree panorama
    imh = ax.imshow(band, extent=(1.2, 8.8, 1.3, 4.8), aspect="auto", alpha=0.85, zorder=1)
    imh.set_clip_path(bx)
    ax.text(5, 4.25, "the Galaxy (CR halo, height H)", ha="center", fontsize=19, color="#F4F1EA", zorder=3)
    rng = np.random.default_rng(2)
    ax.scatter(rng.uniform(2.0, 8.0, 45), rng.uniform(1.8, 3.8, 45), s=22, color="#F59A5C", zorder=2)
    for x in (3.0, 5.0, 7.0):
        ax.add_patch(FancyArrowPatch((x, 6.2), (x, 4.9), arrowstyle="-|>", mutation_scale=24, lw=3, color=INK))
    ax.text(5, 6.35, "sources inject  Q(E)", ha="center", fontsize=19)
    for x in (1.5, 8.5):
        ax.add_patch(FancyArrowPatch((x, 1.7), (x + (1.0 if x > 5 else -1.0), 0.9), arrowstyle="-|>", mutation_scale=24, lw=3, color=ORANGE))
    ax.text(5, 0.55, r"leak out after $\tau_{\rm esc}(E)$", ha="center", fontsize=19, color=ORANGE)
    if balance:
        ax.text(5, 2.75, "in = out", zorder=4, ha="center", va="center", fontsize=34, weight="bold", color=INK,
                bbox=dict(boxstyle="round,pad=0.3", fc=BG, ec=INK, lw=1.5))


def s1():
    fig = canvas(); ax = fig.add_axes([0, 0, 1, 1], facecolor=BG); box(ax); save(fig, "lb_s1.png")


def s2():
    fig = canvas(); ax = fig.add_axes([0, 0, 1, 1], facecolor=BG); box(ax, balance=True); save(fig, "lb_s2.png")


def s3():
    fig = canvas(); ax = fig.add_axes([0.14, 0.15, 0.8, 0.75], facecolor=BG)
    E = np.logspace(0, 3, 50)
    for d, a in ((0.3, 0.45), (0.6, 0.45)):
        ax.loglog(E, 3e7 * (E / 10) ** -d, color=BLUE, lw=2, alpha=a)
    ax.fill_between(E, 3e7 * (E / 10) ** -0.6, 3e7 * (E / 10) ** -0.3, color=BLUE, alpha=0.12, lw=0)
    ax.loglog(E, 3e7 * (E / 10) ** -0.45, color=BLUE, lw=3.5)
    ax.set_xlabel("energy  E  (GeV)"); ax.set_ylabel(r"time in the Galaxy  $\tau_{\rm esc}$  (yr)")
    ax.text(1.3, 3e6, r"$\tau_{\rm esc}\propto E^{-\delta}$, $\delta\approx0.3$–0.6", fontsize=20, color=BLUE)
    ax.text(1.3, 1.6e6, "measured with boron / carbon", fontsize=16, color=GREY)
    ax.text(60, 2.2e7, "higher energy\nleaks out faster", fontsize=17, color=INK)
    ax.set_ylim(1e6, 2e8)
    save(fig, "lb_s3.png")


def s4():
    fig = canvas(); ax = fig.add_axes([0.14, 0.15, 0.8, 0.75], facecolor=BG)
    E = np.logspace(0, 4, 50)
    ax.loglog(E, (E) ** -2.25 * 1, color=ORANGE, lw=3.5, ls="--", label=r"injected: $Q\propto E^{-s_{\rm src}}$")
    ax.loglog(E, (E) ** -2.7 * 0.3, color=INK, lw=3.5, label=r"observed: $N\propto E^{-(s_{\rm src}+\delta)}$")
    ax.annotate("", (3e3, 3e3 ** -2.7 * 0.3), (3e3, 3e3 ** -2.25), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=2))
    ax.text(1.5e2, 2e-8, r"steeper by $\delta$", fontsize=18, color=GREY)
    ax.set_xlabel("energy  E  (GeV)"); ax.set_ylabel("number of CRs  (arb.)")
    ax.legend(frameon=False, fontsize=17, loc="lower left")
    save(fig, "lb_s4.png")


def s5():
    fig = canvas(); ax = fig.add_axes([0.06, 0.1, 0.88, 0.8], facecolor=BG); ax.axis("off")
    ax.set_xlim(1.8, 2.9); ax.set_ylim(0, 1)
    ax.plot([1.85, 2.85], [0.4, 0.4], color=INK, lw=2)
    for v in (1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8):
        ax.plot([v, v], [0.38, 0.42], color=INK, lw=1.5); ax.text(v, 0.31, f"{v:.1f}", ha="center", fontsize=16)
    ax.text(2.35, 0.15, "spectral index  s", ha="center", fontsize=18)
    ax.axvspan(2.1, 2.4, ymin=0.42, ymax=0.62, color=ORANGE, alpha=0.35, lw=0)
    ax.text(2.25, 0.66, "sources must inject\n2.1–2.4", ha="center", fontsize=19, color=ORANGE)
    ax.plot(2.0, 0.4, "o", ms=18, color=BLUE); ax.text(2.0, 0.85, "shock (DSA)\n2.0", ha="center", fontsize=19, color=BLUE)
    ax.plot(2.7, 0.4, "o", ms=18, color=INK); ax.text(2.7, 0.85, "observed\n2.7", ha="center", fontsize=19, color=INK)
    ax.annotate("", (2.4, 0.5), (2.7, 0.5), arrowprops=dict(arrowstyle="<|-|>", color=GREY, lw=2))
    ax.text(2.55, 0.53, r"$\delta$", ha="center", fontsize=22, color=GREY)
    ax.text(1.86, 0.06, "the gap: what escapes is not what the shock holds", fontsize=17, color=INK, weight="bold")
    save(fig, "lb_s5.png")


if __name__ == "__main__":
    s1(); s2(); s3(); s4(); s5()
    print("written to", os.path.abspath(OUT))
