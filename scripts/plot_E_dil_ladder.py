"""T-001 companion figure: one row per SNR, E_max and E_dil on a shared energy axis (easier to read than E_dil vs age).

Same numbers as results/E_dil/E_dil_vs_age.png; toy feasibility estimate, not a fit.
Usage: python -I scripts/plot_E_dil_ladder.py <results/E_dil/E_dil_table.csv> <out.png>
"""
import csv
import sys
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, MUTED, SURFACE = "#1f1f1e", "#52514c", "#8a897f", "#fcfcfb"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "text.color": INK})

rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
by = defaultdict(dict)
for r in rows:
    by[r["SNR"]][r["case"]] = r
snrs = sorted(by, key=lambda s: float(by[s]["A_m_table_d0.5"]["t_yr"]))

fig, ax = plt.subplots(figsize=(10.5, 9.0), dpi=150)
fig.patch.set_facecolor(SURFACE)
ax.set_facecolor(SURFACE)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
# coverage in proton energy (E_p = 10 E_gamma)
ax.axvspan(1, 1e4, color=BLUE, alpha=0.07, lw=0)
ax.axvspan(1e4, 1e6, color=AQUA, alpha=0.08, lw=0)
for x in (1e4, 1e6):
    ax.axvline(x, color=MUTED, lw=0.8)
    ax.axvline(x / 10**0.5, color=MUTED, lw=0.6, ls=":")
ax.text(1.3, len(snrs) - 0.2, "Fermi-LAT reach", color=BLUE, fontsize=8, va="bottom")
ax.text(1.3e4, len(snrs) - 0.2, "TeV reach (IACTs, LHAASO)", color="#0f7d57", fontsize=8, va="bottom")

for i, snr in enumerate(snrs):
    y = len(snrs) - 1 - i
    cs = by[snr]
    a = cs["A_m_table_d0.5"]
    emax = float(a["Ep_max"])
    derived = a["E_max_source"] == "derived"
    # scenario A: delta band (0.7 -> 0.3) and delta=0.5 point, joined to E_max by a thin line
    lo, hi = float(cs["A_m_table_d0.7"]["Ep_dil"]), float(cs["A_m_table_d0.3"]["Ep_dil"])
    ax.plot([lo, hi], [y + 0.24] * 2, color=BLUE, lw=5, alpha=0.25, solid_capstyle="butt")
    ax.plot([emax, float(a["Ep_dil"])], [y + 0.24] * 2, color=BLUE, lw=0.8)
    ax.plot(float(a["Ep_dil"]), y + 0.24, "o", color=BLUE, ms=5)
    for case, col, dy in (("B_Dout26_d0.5", ORANGE, -0.22), ("B_Dout27_d0.5", AQUA, -0.36)):
        e = float(cs[case]["Ep_dil"])
        at_break = cs[case]["dil_at_break_flag"] == "True"
        ax.plot(e, y + dy, "o", color=col, ms=5, mfc=SURFACE if at_break else col, zorder=5)
    ax.plot(emax, y, "s", color=INK, ms=6, mfc=SURFACE if derived else INK, zorder=4)
    name = a["Name"] if a["Name"] not in ("-", "") else snr
    tev = a["tev_spectrum"]
    psr = a["psr_pwn_confusion"].startswith("yes")
    tag = {"yes": "TeV ✓", "confused": "TeV ?", "preliminary": "TeV prelim.", "upper limits": "TeV UL"}.get(tev, "no TeV")
    ax.text(0.012, y, f"{name}", ha="right", va="center", fontsize=8.5, color=INK, transform=ax.get_yaxis_transform())
    ax.text(1.005, y, f"{float(a['t_yr']) / 1e3:.1f} kyr · {tag}{' · PWN' if psr else ''}", ha="left", va="center",
            fontsize=7.5, color=INK2, transform=ax.get_yaxis_transform())

ax.set_xscale("log")
ax.set_xlim(0.05, 3e8)
ax.set_ylim(-0.8, len(snrs) + 0.6)
ax.set_yticks([])
ax.set_xlabel("proton energy E$_p$ (GeV)")
sec = ax.secondary_xaxis("top", functions=(lambda x: 0.1 * x, lambda x: 10 * x))
sec.set_xlabel("γ-ray energy E$_\\gamma$ ≈ 0.1 E$_p$ (GeV)")
h = [plt.Line2D([], [], marker="s", color=INK, ls="", ms=6, label="E$_{\\max}$ (filled: table E$_{\\rm br}$; open: derived)"),
     plt.Line2D([], [], marker="o", color=BLUE, ls="-", lw=0.8, ms=5, label="E$_{\\rm dil}$, scenario A (D$_{\\rm out}$ = D$_{\\rm sh}$), δ = 0.5"),
     plt.Line2D([], [], color=BLUE, lw=5, alpha=0.25, label="scenario A, δ = 0.7 (left end) to 0.3 (right end)"),
     plt.Line2D([], [], marker="o", color=ORANGE, ls="", ms=5, label="E$_{\\rm dil}$, scenario B, D$_{\\rm out,0}$ = 10$^{26}$, δ = 0.5"),
     plt.Line2D([], [], marker="o", color=AQUA, ls="", ms=5, label="E$_{\\rm dil}$, scenario B, D$_{\\rm out,0}$ = 10$^{27}$, δ = 0.5"),
     plt.Line2D([], [], marker="o", color=MUTED, mfc=SURFACE, ls="", ms=5, label="open circle: E$_{\\rm dil}$ ≤ E$_{\\max}$ (dilution starts at the break)")]
ax.legend(handles=h, loc="upper center", bbox_to_anchor=(0.5, -0.07), ncol=2, fontsize=7.5, frameon=False)
fig.suptitle("T-001: where the diluted tail starts, one row per SNR (sorted by age; read left → right)",
             x=0.12, ha="left", y=0.985, fontsize=10)
ax.text(0.0, -0.035, "Dotted lines: half a decade below each instrument's upper edge. A point left of the dotted line "
        "is 'measurable', between dotted and solid 'marginal', right of the solid line 'not measurable'.",
        transform=ax.transAxes, fontsize=7, color=MUTED, va="top")
fig.subplots_adjust(left=0.12, right=0.84, top=0.88, bottom=0.17)
fig.savefig(sys.argv[2], facecolor=SURFACE)
print("wrote", sys.argv[2])
