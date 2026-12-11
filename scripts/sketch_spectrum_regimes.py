"""Schematic (not a fit) of the proton spectrum around an SNR, with three regimes:
confined (< E_br), transition (escape history), diluted tail (r_d > R, extra 3δ/2).

Illustrative parameters: s = 2.2, δ = 0.5, m = 0.5, so E_dil/E_br = [2(1-m)/m^2]^(1/δ) = 16
(scenario A in notes/2026-11-27_celli_note_reply.md). The escape-history
steepening in the transition region (0.4) is an arbitrary illustrative value.
Instrument bands assume E_p,br = 100 GeV and E_gamma ≈ 0.1 E_p.

Usage: python -I scripts/sketch_spectrum_regimes.py <output.png>
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

S, DELTA, M = 2.2, 0.5, 0.5
D_HIST = 0.4                        # illustrative escape-history steepening
E_DIL = (2 * (1 - M) / M**2) ** (1 / DELTA)   # = 16 for m = 0.5, δ = 0.5
W = 0.35                            # width of the smooth transitions (in ln E)

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, MUTED, SURFACE = "#1f1f1e", "#52514c", "#8a897f", "#fcfcfb"


def sig(z):
    return 1 / (1 + np.exp(-z))


def log_slope(lnx, with_dilution=True, dilution_at_break=False):
    """d ln(E^2 N)/d ln E."""
    k = -(S - 2) - D_HIST * sig(lnx / W)
    if with_dilution:
        x0 = 0.0 if dilution_at_break else np.log(E_DIL)
        k = k - 1.5 * DELTA * sig((lnx - x0) / W)
    return k


lnx = np.linspace(np.log(1e-2), np.log(1e4), 2000)


def curve(**kw):
    k = log_slope(lnx, **kw)
    ln_y = np.concatenate([[0], np.cumsum(0.5 * (k[1:] + k[:-1]) * np.diff(lnx))])
    return np.exp(lnx), np.exp(ln_y - ln_y[np.argmin(abs(lnx))])


x, y = curve()
_, y_naive = curve(dilution_at_break=True)

fig, (ax, axi) = plt.subplots(2, 1, figsize=(9, 6.2), dpi=150, sharex=True,
                              gridspec_kw=dict(height_ratios=[5, 0.9], hspace=0.05))
fig.patch.set_facecolor(SURFACE)
ax.set_facecolor(SURFACE)
axi.set_facecolor(SURFACE)

# regime shading (light tints) with direct labels
for lo, hi, col, title, sub in [
    (1e-2, 1.0, BLUE, "confined", f"N ∝ E$^{{-s}}$, s = {S}"),
    (1.0, E_DIL, ORANGE, "transition", "escaped, still inside R\n(escape history)"),
    (E_DIL, 1e4, AQUA, "diluted tail", "r$_d$ > R:  s + 3δ/2"),
]:
    ax.axvspan(lo, hi, color=col, alpha=0.10, lw=0)
    xm = np.sqrt(lo * hi)
    ax.text(xm, 25, title, ha="center", va="top", fontsize=11, color=INK, weight="bold")
    ax.text(xm, 15, sub, ha="center", va="top", fontsize=9, color=INK2)

ax.plot(x, y_naive, color=MUTED, lw=1.5, ls=(0, (4, 3)))
ax.plot(x, y, color=BLUE, lw=2.2)

ax.axvline(1.0, color=INK2, lw=0.8)
ax.axvline(E_DIL, color=INK2, lw=0.8, ls=":")
ax.text(1.0, 2.5e-4, " E$_{\\rm br}$", color=INK2, fontsize=9, va="bottom")
ax.text(E_DIL, 2.5e-4, " E$_{\\rm dil}$ ≈ 16 E$_{\\rm br}$\n (m = 0.5, δ = 0.5)", color=INK2, fontsize=9,
        va="bottom")

# labels on the curves
i = np.searchsorted(x, 800)
ax.annotate("expected spectrum", (x[i], y[i]), xytext=(150, 0.25), color=INK, fontsize=9,
            arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
j = np.searchsorted(x, 60)
ax.annotate("if 3δ/2 applied right at the break\n(fitting near the break would bias δ)",
            (x[j], y_naive[j]), xytext=(0.03, 0.006), color=INK2, fontsize=9,
            arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))

# instrument coverage (assumes E_p,br = 100 GeV, E_gamma ≈ 0.1 E_p)
for lo, hi, lab, yb in [(1e-2, 50, "Fermi-LAT (γ: 0.1–500 GeV)", 1.0),
                        (30, 1e4, "H.E.S.S. / LHAASO (γ: 0.3–100 TeV)", 0.0)]:
    axi.plot([lo, hi], [yb, yb], color=INK2, lw=3, solid_capstyle="butt")
    axi.text(np.sqrt(lo * hi), yb + 0.18, lab, ha="center", va="bottom", fontsize=8.5, color=INK2)
axi.set_ylim(-0.4, 1.7)
axi.set_yticks([])
axi.axvline(1.0, color=INK2, lw=0.8)
axi.axvline(E_DIL, color=INK2, lw=0.8, ls=":")
for sp in ("top", "right", "left"):
    axi.spines[sp].set_visible(False)
axi.spines["bottom"].set_color(MUTED)
axi.tick_params(colors=INK2, labelsize=9)

ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(1e-2, 1e4)
ax.set_ylim(2e-4, 60)
axi.set_xlabel("proton energy  E$_p$ / E$_{p,\\rm br}$", color=INK)
ax.set_ylabel("E$^2$ N(E)  inside the remnant  (arbitrary units)", color=INK)
ax.set_title("Schematic proton spectrum around an SNR: three regimes (illustrative, not a fit)",
             fontsize=11, color=INK, loc="left")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for s in ("left", "bottom"):
    ax.spines[s].set_color(MUTED)
ax.tick_params(colors=INK2, labelsize=9)
ax.grid(False)
fig.text(0.01, 0.01, "Instrument bars assume E$_{p,\\rm br}$ = 100 GeV and E$_\\gamma$ ≈ 0.1 E$_p$. "
         "Transition steepening (0.4) is arbitrary; s = 2.2, δ = 0.5.", fontsize=7.5, color=MUTED)
fig.subplots_adjust(left=0.09, right=0.98, top=0.93, bottom=0.13)
fig.savefig(sys.argv[1], facecolor=SURFACE)
print("wrote", sys.argv[1])
