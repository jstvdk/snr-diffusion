"""Figures for the IC 443 dilution best case (toy-model fit, not a measurement of D).

Usage (naima env): python -I scripts/plot_IC443_dilution.py results/IC443_dilution
Reads curves.json, summary.json, chi2_map.npz, tev_inputs.csv written by scripts/model_IC443_dilution.py.
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BLUE, ORANGE, AQUA, RED, PURPLE = "#2a78d6", "#eb6834", "#1baf7a", "#c8384a", "#7a5cc7"
INK, INK2, MUTED, SURFACE = "#1f1f1e", "#52514c", "#8a897f", "#fcfcfb"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "text.color": INK})
TEV_COL = {"MAGIC": PURPLE, "VERITAS": ORANGE, "LHAASO-WCDA": "#b08a1e"}

d = Path(sys.argv[1])
C = json.load(open(d / "curves.json"))
S = json.load(open(d / "summary.json"))
Z = np.load(d / "chi2_map.npz")
EG = np.array(C["EG"])
fe = {k: np.array(v) if isinstance(v, list) else v for k, v in C["fermi"].items()}
tev_rows = C["tev_rows"]

MODELS = [  # key, label, colour, style
    ("uniform|0.5|A_Emax239", "The supervisor's reading: E$_{\\max}$ = 239 GeV, D$_{\\rm out}$ = D$_{\\rm sh}$, uniform gas", RED, "--"),
    ("uniform|0.5|B265", "Uniform gas, D$_{\\rm out,0}$ = 10$^{26.5}$", BLUE, "-"),
    ("thin|0.5|A", "Thin dense layer (ℓ = 0.1R), D$_{\\rm out}$ = D$_{\\rm sh}$", AQUA, "-"),
]


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_facecolor(SURFACE)


def bpl(E):
    b = S["broken_pl"]
    return 10 ** b["lA"] * (E / b["Eb"]) ** (2 - b["g1"]) * (1 + (E / b["Eb"]) ** 2) ** (-(b["g2"] - b["g1"]) / 2)


def tev_butterfly(r, n=40):
    E = np.logspace(np.log10(float(r["Emin_TeV"])), np.log10(float(r["Emax_TeV"])), n)
    N0, dN, g, dg, E0 = (float(r[k]) for k in ("N0_per_TeV_cm2_s", "N0_err", "index", "index_err", "E0_TeV"))
    y = N0 * (E / E0) ** -g * E**2 * 1.602
    sl = np.sqrt((dN / N0) ** 2 + (dg * np.log(E / E0)) ** 2)
    return E * 1e3, y, y * np.exp(-sl), y * np.exp(sl)


# ---------------------------------------------------------------- Fig 1: SED + residuals
fig, (ax, axr) = plt.subplots(2, 1, figsize=(8.2, 6.4), dpi=150, sharex=True, gridspec_kw=dict(height_ratios=[3, 1]))
fig.patch.set_facecolor(SURFACE)
for a in (ax, axr):
    style(a)
u = fe["use"]
ax.errorbar(fe["E"][u], fe["y"][u], yerr=fe["err"][u],
            xerr=[fe["E"][u] - fe["lo"][u], fe["hi"][u] - fe["E"][u]], fmt="o", color=INK, ms=4, lw=0.8,
            label="Fermi-LAT FL16Y bands (J0617.2+2234e)", zorder=5)
ax.plot(fe["E"][~u], fe["y"][~u], "v", color=MUTED, ms=5, label="50–100 MeV band (√TS < 1, not fitted)")
for r in tev_rows:
    if r.get("use_as") == "index":
        continue
    E, y, lo, hi = tev_butterfly(r)
    col = TEV_COL[r["instrument"]]
    ax.fill_between(E, lo, hi, color=col, alpha=0.22, lw=0)
    ax.plot(E, y, color=col, lw=1.2, label=f"{r['instrument']} power law (Γ = {r['index']} ± {r['index_err']})")
ax.plot([5e4], [0.17e-15 * 2500 * 1.602], marker="v", color="#b08a1e", ms=7, ls="",
        label="LHAASO-KM2A UL at 50 TeV (secondary, via HAWC 2025)")
for k, lab, col, ls in MODELS:
    cv = C["curves"][k]
    ax.plot(EG, cv["sed"], color=col, ls=ls, lw=1.8, label=f"{lab}  (χ² = {cv['chi2']:.0f})")
ax.plot(EG, bpl(EG), color=MUTED, lw=1, ls=":", label=f"data-driven broken PL: Γ {S['broken_pl']['g1']:.2f} → {S['broken_pl']['g2']:.2f}")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(0.05, 3e5)
ax.set_ylim(3e-14, 3e-10)
ax.set_ylabel("E² dN/dE (erg cm⁻² s⁻¹)")
ax.legend(fontsize=6.6, frameon=False, loc="lower left")
ax.set_title("IC 443: Fermi-LAT + TeV with three escape/dilution pictures (δ = 0.5, all fitted to the same data;\n"
             "LHAASO-WCDA enters only through its index 2.92 ± 0.14 over 1–25 TeV)", loc="left", fontsize=8.5)
# residuals
for k, lab, col, ls in MODELS:
    cv = np.array(C["curves"][k]["sed"])
    m = 10 ** np.interp(np.log10(fe["E"][u]), np.log10(EG), np.log10(cv))
    axr.errorbar(fe["E"][u] * (1.08 if col == BLUE else 0.93 if col == AQUA else 1.0), (fe["y"][u] - m) / fe["err"][u],
                 yerr=1, fmt="o", ms=3, color=col, lw=0.6)
    tp = C["tev"]
    Et = np.array([p["E"] for p in tp])
    mt = 10 ** np.interp(np.log10(Et), np.log10(EG), np.log10(cv))
    axr.errorbar(Et, (np.array([p["y"] for p in tp]) - mt) / np.array([p["err"] for p in tp]), yerr=1,
                 fmt="s", ms=3, color=col, lw=0.6, mfc=SURFACE)
axr.axhline(0, color=MUTED, lw=0.7)
axr.set_ylabel("(data − model)/σ")
axr.set_xlabel("γ-ray energy E$_\\gamma$ (GeV)")
axr.set_ylim(-6, 6)
axr.text(0.06, 4.6, "circles: Fermi bands · squares: TeV pseudo-points (2 per power law, ±20% cross-calibration)",
         fontsize=6.8, color=MUTED)
fig.tight_layout()
fig.savefig(d / "fig1_sed.png", facecolor=SURFACE)

# ---------------------------------------------------------------- Fig 2: local photon index
fig, ax = plt.subplots(figsize=(8.2, 4.4), dpi=150)
fig.patch.set_facecolor(SURFACE)
style(ax)
ax.axvspan(0.1, 1000, color=BLUE, alpha=0.05, lw=0)
ax.axvspan(100, 1e5, color=AQUA, alpha=0.05, lw=0)
ax.text(0.12, 1.62, "Fermi-LAT", color=BLUE, fontsize=7.5)
ax.text(1.2e4, 1.62, "TeV (IACT / LHAASO)", color=AQUA, fontsize=7.5)
for k, lab, col, ls in MODELS:
    ax.plot(EG, C["curves"][k]["gamma"], color=col, ls=ls, lw=1.8, label=lab)
# Fermi local index between adjacent bands
y, e, E = fe["y"][u], fe["err"][u], fe["E"][u]
for i in range(y.size - 1):
    g = 2 - np.log(y[i + 1] / y[i]) / np.log(E[i + 1] / E[i])
    ge = np.sqrt((e[i] / y[i]) ** 2 + (e[i + 1] / y[i + 1]) ** 2) / np.log(E[i + 1] / E[i])
    ax.errorbar(np.sqrt(E[i] * E[i + 1]), g, yerr=ge, xerr=[[np.sqrt(E[i] * E[i + 1]) - E[i]], [E[i + 1] - np.sqrt(E[i] * E[i + 1])]],
                fmt="o", color=INK, ms=4, lw=0.8, label="Fermi: index between adjacent bands" if i == 0 else None)
for r in tev_rows:
    a, b, g, dg = (float(r[k]) for k in ("Emin_TeV", "Emax_TeV", "index", "index_err"))
    col = TEV_COL[r["instrument"]]
    ax.fill_between([a * 1e3, b * 1e3], g - dg, g + dg, color=col, alpha=0.25, lw=0)
    ax.plot([a * 1e3, b * 1e3], [g, g], color=col, lw=1.6, label=f"{r['instrument']} index ± 1σ")
b = S["broken_pl"]
ax.axhline(b["g1"] + 1.5 * 0.5, color=MUTED, lw=0.7, ls=":")
ax.text(0.12, b["g1"] + 0.75 + 0.03, "Γ$_1$ + 3δ/2 for δ = 0.5 (naive diluted-tail slope)", fontsize=7, color=MUTED)
ax.set_xscale("log")
ax.set_xlim(0.1, 3e5)
ax.set_ylim(1.5, 4.2)
ax.set_xlabel("γ-ray energy E$_\\gamma$ (GeV)")
ax.set_ylabel("local photon index Γ = −dlnF/dlnE")
ax.set_title("Where the steepening sits: local photon index, models vs data (δ = 0.5)", loc="left", fontsize=9)
ax.legend(fontsize=6.8, frameon=False, loc="upper left", ncol=2)
fig.tight_layout()
fig.savefig(d / "fig2_local_index.png", facecolor=SURFACE)

# ---------------------------------------------------------------- Fig 3: chi2 maps
deltas, logDs = Z["deltas"], Z["logDs"]
fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.2), dpi=150, sharey=True)
fig.patch.set_facecolor(SURFACE)
ndata = S["ndata_joint"]
for ax, g, title in zip(axs, ("uniform", "thin"), ("Uniform gas inside R", "Thin dense layer at the shock (ℓ = 0.1R)")):
    style(ax)
    M = Z[g]
    scale = max(1.0, np.nanmin(M) / (ndata - 5))           # rescale only if reduced chi2 > 1
    dchi = (M - np.nanmin(M)) / scale
    im = ax.pcolormesh(logDs, deltas, np.clip(dchi, 0, 40), cmap="Blues_r", shading="nearest", vmin=0, vmax=40)
    ax.contour(logDs, deltas, dchi, levels=[2.3, 6.2], colors=[INK, INK2], linewidths=[1.2, 0.8], linestyles=["-", "--"])
    A = Z[f"scenA_{g}"]
    dA = (A[:, 2] - np.nanmin(M)) / scale
    sc = ax.scatter(A[:, 1], A[:, 0], c=np.clip(dA, 0, 40), cmap="Blues_r", vmin=0, vmax=40, edgecolors=RED, s=26,
                    linewidths=1.0, marker="D", zorder=4)
    i, j = np.unravel_index(np.nanargmin(M), M.shape)
    ax.plot(logDs[j], deltas[i], marker="*", color=ORANGE, ms=12, mec=INK, mew=0.6, zorder=5)
    ax.axhspan(*(2 / 3 * np.array([b["dgamma_lo"], b["dgamma_hi"]])), color=ORANGE, alpha=0.12, lw=0)
    ax.set_title(f"{title}   (χ²$_{{\\min}}$ = {np.nanmin(M):.1f} / {ndata} pts)", loc="left", fontsize=8.5)
    ax.set_xlabel("log$_{10}$ D$_{\\rm out,0}$ at 10 GeV (cm² s⁻¹)")
axs[0].set_ylabel("δ  (D ∝ E$^\\delta$)")
for ax in axs:
    ax.set_ylim(deltas[0] - 0.025, deltas[-1] + 0.025)
cb = fig.colorbar(im, ax=axs, shrink=0.85, pad=0.015)
cb.set_label("Δχ² from best point (contours 2.3, 6.2)")
fig.savefig(d / "fig3_chi2_map.png", facecolor=SURFACE, bbox_inches="tight")
print("wrote figs to", d)
