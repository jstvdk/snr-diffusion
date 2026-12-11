"""Extra proton-spectrum steepening above the break, split into escape-history and diffusion terms.

Uses the Celli & Morlino 2026 (arXiv:2609.35093, Table 1) IC 443 parameters: t = 8 kyr, t_Sed = 551 yr,
p_max decay index (their "delta", our beta) = 3, p_M = 100 TeV, D_out = 0.3 D_Gal with D_Gal = 1e28 (E/10 GeV)^(1/3).
R = 7.7 pc (their TL&M radius); release radius a = R (t_esc/t)^0.4. Gas: uniform sphere r < R (their Sedov interior
profile is NOT included). Toy reconstruction, not their calculation.

Asymptotic (diluted, r_d >> R) extra steepening:  dq = 3 delta_D / 2  +  (3 / (2 beta)) t_esc / (t - t_esc)
Exact: dq = -dln f_in / dln E with the shell-source fraction f_in (scripts/model_IC443_dilution.frac_inside).

Usage: python -I scripts/plot_escape_vs_diffusion_terms.py <out.png>
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from model_IC443_dilution import PC, YR, frac_inside  # noqa: E402

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, MUTED, SURFACE = "#1f1f1e", "#52514c", "#8a897f", "#fcfcfb"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "text.color": INK})

t, tS, beta, EM, R, dD = 8000.0, 551.0, 3.0, 1e5, 7.7 * PC, 1 / 3
Emax = EM * (t / tS) ** (-beta)
E = np.logspace(np.log10(Emax) + 0.02, np.log10(EM) - 0.3, 400)
tesc = tS * (E / EM) ** (-1 / beta)
w = np.sqrt(4 * 0.3e28 * (E / 10) ** dD * (t - tesc) * YR)
f = frac_inside(R, R * (tesc / t) ** 0.4, w)
exact = -np.gradient(np.log(f), np.log(E))
diff_term = np.full_like(E, 1.5 * dD)
esc_term = 1.5 / beta * tesc / (t - tesc)

fig, ax = plt.subplots(figsize=(7.6, 4.3), dpi=150)
fig.patch.set_facecolor(SURFACE)
ax.set_facecolor(SURFACE)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.fill_between(E, 0, diff_term, color=BLUE, alpha=0.18, lw=0, label="diffusion term 3δ$_D$/2 (δ$_D$ = 1/3)")
ax.fill_between(E, diff_term, diff_term + esc_term, color=ORANGE, alpha=0.25, lw=0,
                label="escape-history term (3/2β)·t$_{\\rm esc}$/(t − t$_{\\rm esc}$), β = 3")
ax.plot(E, exact, color=INK, lw=1.8, label="exact (shell source, uniform gas in R)")
ax.axvline(Emax, color=MUTED, lw=0.8, ls="--")
ax.text(Emax * 1.08, 2.85, f"E$_{{\\max}}$(now) ≈ {Emax:.0f} GeV", fontsize=7.5, color=INK2)
for e, lab in ((10 * Emax, "×10"), (100 * Emax, "×100"), (1000 * Emax, "×1000")):
    ax.axvline(e, color=MUTED, lw=0.5, ls=":")
    ax.text(e * 1.05, 2.85, lab, fontsize=7, color=MUTED)
ax.set_xscale("log")
ax.set_ylim(0, 3.0)
ax.set_xlim(E[0], E[-1])
ax.set_xlabel("proton energy E$_p$ (GeV)   [γ-ray energy ≈ 0.1 E$_p$]")
ax.set_ylabel("extra steepening Δq of the proton spectrum")
ax.set_title("IC 443 with Celli & Morlino 2026 parameters: what sets the slope above the break", loc="left", fontsize=9)
ax.legend(fontsize=7.5, frameon=False, loc="upper right", bbox_to_anchor=(1.0, 0.92))
fig.tight_layout()
fig.savefig(sys.argv[1], facecolor=SURFACE)
print("wrote", sys.argv[1])
