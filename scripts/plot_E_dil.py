"""T-001 figure: E_dil (proton energy) vs SNR age, with E_max and instrument coverage.

Toy feasibility estimate, not a fit. Colours/style follow scripts/plot_escape_explainer.py.
Usage: python -I scripts/plot_E_dil.py <results/E_dil/E_dil_table.csv> <out.png>
"""
import csv
import sys
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, MUTED, SURFACE = "#1f1f1e", "#52514c", "#8a897f", "#fcfcfb"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "text.color": INK})

rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
by = defaultdict(dict)
for r in rows:
    by[r["SNR"]][r["case"]] = r
LABEL = {"W28", "W44", "W49B", "W51C", "IC 443", "Cas A", "CTB 37A", "Puppis A", "S147", "Cygnus Loop"}


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_facecolor(SURFACE)


fig, axs = plt.subplots(1, 2, figsize=(12, 5.2), dpi=150, sharey=True)
fig.patch.set_facecolor(SURFACE)
panels = [("Scenario A: D$_{\\rm out}$ = D$_{\\rm sh}$ (table m)", [("A_m_table", BLUE, 1.0)]),
          ("Scenario B: D$_{\\rm out,0}$ = 10$^{26}$ / 10$^{27}$ cm²/s at 10 GeV",
           [("B_Dout26", ORANGE, 0.93), ("B_Dout27", AQUA, 1.07)])]
for ax, (title, cases) in zip(axs, panels):
    style(ax)
    # coverage in PROTON energy (E_p = 10 E_γ): Fermi 0.1–1000 GeV γ, TeV 0.1–100 TeV γ
    ax.axhspan(1, 1e4, color=BLUE, alpha=0.06, lw=0)
    ax.axhspan(1e3, 1e6, color=AQUA, alpha=0.06, lw=0)
    for y, txt in ((1e4, "Fermi-LAT upper edge (1 TeV γ)"), (1e6, "TeV upper edge (100 TeV γ)")):
        ax.axhline(y, color=MUTED, lw=0.8)
        ax.axhline(y / 10**0.5, color=MUTED, lw=0.6, ls=":")
        ax.text(4e2, y * 1.25, txt, fontsize=7.5, color=INK2, va="bottom")
    ax.text(4e2, 1e6 / 10**0.5 / 1.3, "dotted: half a decade below edge (measurable limit)", fontsize=7, color=MUTED, va="top")
    for snr, cs in by.items():
        r0 = cs["A_m_table_d0.5"]
        t, tmin, tmax = float(r0["t_yr"]), float(r0["t_min"]), float(r0["t_max"])
        derived = r0["E_max_source"] == "derived"
        for cname, col, xf in cases:
            lo = float(cs[f"{cname}_d0.7"]["Ep_dil"])
            hi = float(cs[f"{cname}_d0.3"]["Ep_dil"])
            mid = cs[f"{cname}_d0.5"]
            ax.plot([t * xf] * 2, [lo, hi], color=col, lw=3, alpha=0.35, solid_capstyle="butt")
            ax.errorbar(t * xf, float(mid["Ep_dil"]),
                        yerr=[[float(mid["Ep_dil"]) - float(mid["Ep_dil_min"])],
                              [float(mid["Ep_dil_max"]) - float(mid["Ep_dil"])]],
                        fmt="o", ms=4, color=col, mfc=col if not derived else SURFACE, elinewidth=0.7, capsize=0)
        emax = float(r0["Ep_max"])
        ax.errorbar(t, emax, xerr=[[t - tmin], [tmax - t]], fmt="s", ms=4, color=INK,
                    mfc=INK if not derived else SURFACE, elinewidth=0.6, capsize=0, zorder=3)
        if r0["Name"] in LABEL:
            ax.annotate(r0["Name"], (t, emax), xytext=(4, -9), textcoords="offset points", fontsize=7, color=INK2)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(2e2, 3e5)
    ax.set_ylim(0.05, 3e8)
    ax.set_xlabel("SNR age t (yr)")
    ax.set_title(title, loc="left", fontsize=9.5)
axs[0].set_ylabel("proton energy E$_p$ (GeV)")
sec = axs[1].secondary_yaxis("right", functions=(lambda x: 0.1 * x, lambda x: 10 * x))
sec.set_ylabel("γ-ray energy E$_\\gamma$ ≈ 0.1 E$_p$ (GeV)")
h = [plt.Line2D([], [], marker="s", color=INK, ls="", ms=4, label="E$_{\\max}$ (filled: table E$_{\\rm br}$; open: derived, shown for δ = 0.5)"),
     plt.Line2D([], [], marker="o", color=BLUE, ls="", ms=4, label="E$_{\\rm dil}$, δ = 0.5 (bar: age/distance range)"),
     plt.Line2D([], [], color=BLUE, lw=3, alpha=0.35, label="band: δ = 0.7 (low) to 0.3 (high)"),
     plt.Line2D([], [], marker="o", color=ORANGE, ls="", ms=4, label="B, D$_{\\rm out,0}$ = 10$^{26}$"),
     plt.Line2D([], [], marker="o", color=AQUA, ls="", ms=4, label="B, D$_{\\rm out,0}$ = 10$^{27}$ (≈ E$_{\\max}$ for most)")]
fig.legend(handles=h, loc="lower center", ncol=5, fontsize=7.5, frameon=False)
fig.text(0.01, 0.955, "T-001 toy estimate: E$_{\\rm dil}$ where r$_d$ = √(4 D$_{\\rm out}$ t) = R; clipped to E$_{\\max}$ "
         "when smaller. Table E$_{\\rm br}$ taken as a proton energy. Shading: Fermi-LAT (blue), TeV (green) coverage.",
         fontsize=8, color=MUTED)
fig.subplots_adjust(left=0.06, right=0.93, top=0.89, bottom=0.17, wspace=0.05)
fig.savefig(sys.argv[2], facecolor=SURFACE)
print("wrote", sys.argv[2])
