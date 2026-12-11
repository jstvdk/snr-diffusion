"""Figures for notes/2026-11-27_escape_dilution_explainer.md (uses scripts/toy_escape_model.py).

Usage: python -I scripts/plot_escape_explainer.py <outdir>
Writes fig1_stages.png, fig2_geometry.png, fig3_E_t_plane.png, fig4_spectra.png.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import toy_escape_model as T  # noqa: E402

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, MUTED, SURFACE = "#1f1f1e", "#52514c", "#8a897f", "#fcfcfb"
RAMP = ["#86b6ef", "#5598e7", "#2a78d6", "#1c5cab", "#0d366b"]   # time: light → dark
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "text.color": INK})


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_facecolor(SURFACE)


# ---------------------------------------------------------------- fig 1: stages (spatial schematic)
fig, axs = plt.subplots(1, 3, figsize=(12, 4.6), dpi=150)
fig.patch.set_facecolor(SURFACE)
titles = [
    "1  Young (t ≲ t$_{\\rm Sed}$): E$_{\\max}$ rising\nall particles confined → spectrum has a cutoff",
    "2  E$_{\\max}$ falling: particles above it escape\nbut r$_d$ < R: still inside the gas",
    "3  r$_d$ > R: escaped particles diluted\n(older, or larger D outside)",
]
for ax, ttl, (Rs, rd, big) in zip(axs, titles, [(0.45, 0, False), (0.75, 0.16, False), (0.6, 1.15, True)]):
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.3, 1.3)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(ttl, fontsize=9.5, loc="left", color=INK)
    if big:
        ax.add_patch(Circle((0, 0), rd, color=AQUA, alpha=0.18, lw=0))
        ax.text(0, -1.22, "escaped particles, r$_d$ ≫ R\nonly ~(R/r$_d$)³ still inside the gas",
                ha="center", fontsize=8.5, color=INK2)
    elif rd > 0:
        ax.add_patch(Wedge((0, 0), Rs + rd, 0, 360, width=2 * rd, color=ORANGE, alpha=0.22, lw=0))
        ax.annotate("escaped particles spread\n± r$_d$ around the shell", (Rs + rd * 0.7, 0.35),
                    xytext=(0.35, 1.05), fontsize=8.5, color=INK2,
                    arrowprops=dict(arrowstyle="-", color=INK2, lw=0.7))
    ax.add_patch(Circle((0, 0), Rs, fill=True, color=BLUE, alpha=0.08, lw=0))
    ax.add_patch(Circle((0, 0), Rs, fill=False, color=BLUE, lw=2))
    ax.add_patch(Wedge((0, 0), Rs + 0.07 * Rs, 0, 360, width=0.07 * Rs, color=BLUE, alpha=0.45, lw=0))
    ax.annotate("", xy=(Rs, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=INK2, lw=0.8))
    ax.text(Rs / 2, 0.05, "R(t)", ha="center", fontsize=8.5, color=INK2)
    if not big:
        ax.text(0, -Rs - (rd + 0.1 if rd else 0.12), "shock + precursor\nl$_d$ = D$_{\\rm sh}$/V ≈ 0.03–0.1 R",
                ha="center", va="top", fontsize=8, color=BLUE)
    else:
        ax.text(0, Rs * 0.35, "shock + precursor", ha="center", fontsize=8, color=BLUE)
fig.text(0.01, 0.02, "D zones: D$_{\\rm sh}$ (suppressed, self-generated turbulence) within ~l$_d$ of the shock; "
         "D$_{\\rm out}$ where escaped particles travel (scenario A: = D$_{\\rm sh}$, B: ≫ D$_{\\rm sh}$); "
         "D$_{\\rm Gal}$ ≈ 10$^{28}$ cm²/s far away. Not to scale.", fontsize=8, color=MUTED)
fig.subplots_adjust(left=0.01, right=0.99, top=0.85, bottom=0.08, wspace=0.05)
fig.savefig(out / "fig1_stages.png", facecolor=SURFACE)
plt.close(fig)

# ---------------------------------------------------------------- fig 2: geometry (shell source)
fig, ax = plt.subplots(figsize=(8, 4.4), dpi=150)
fig.patch.set_facecolor(SURFACE)
style(ax)
r = np.linspace(1e-3, 3.5, 800)
for rd, c in zip([0.1, 0.3, 1.0, 3.0], RAMP[1:]):
    s2 = rd**2
    g = (np.exp(-((r - 1) ** 2) / s2) - np.exp(-((r + 1) ** 2) / s2)) / (np.sqrt(np.pi) * rd)
    prof = r * g                                    # = 4π r² n(r) per particle, a = 1
    rr = np.linspace(1e-6, 1, 400)
    gg = (np.exp(-((rr - 1) ** 2) / s2) - np.exp(-((rr + 1) ** 2) / s2)) / (np.sqrt(np.pi) * rd)
    fin = np.trapezoid(rr * gg, rr)
    ax.plot(r, prof, color=c, lw=2)
    lx, ly = {0.1: (1.12, 4.6), 0.3: (1.3, 1.95), 1.0: (1.75, 0.8), 3.0: (2.6, 0.38)}[rd]
    ax.text(lx, ly, f"r$_d$ = {rd:g} R  →  {fin*100:.0f}% inside r < R", color=INK, fontsize=8.5)
ax.axvspan(0, 1, color=BLUE, alpha=0.07, lw=0)
ax.axvline(1, color=BLUE, lw=1.5)
ax.text(0.5, 3.2, "inside the remnant\n(shocked gas)", ha="center", color=BLUE, fontsize=9)
ax.text(0.97, 5.9, "shock: particles released here", ha="right", color=BLUE, fontsize=9)
ax.text(2.2, 3.6, "outside: ambient (upstream) gas, still emits,\nand the expanding shock sweeps it up again.\n"
        "So for r$_d$ ≪ R the particles stay in gas either way:\nno dilution. Dilution = spread over r$_d$ ≫ R.",
        color=INK2, fontsize=8.5, va="top")
ax.set_xlabel("distance from the remnant centre  r / R")
ax.set_ylabel("particles per unit radius (4πr² n)")
ax.set_xlim(0, 3.6)
ax.set_ylim(0, 6.3)
ax.set_title("Escaped particles start at the shock (a shell) and spread in both directions",
             loc="left", fontsize=10)
fig.text(0.01, 0.01, "Exact 3D diffusion from a static shell of radius R; r$_d$ = √(4Dτ). The toy model uses R at "
         "release as the source and R now as the counting sphere.",
         fontsize=7.5, color=MUTED)
fig.subplots_adjust(left=0.08, right=0.98, top=0.92, bottom=0.17)
fig.savefig(out / "fig2_geometry.png", facecolor=SURFACE)
plt.close(fig)

# ---------------------------------------------------------------- fig 3: energy–time plane
envelope = np.maximum.accumulate(T.Emax)
fig, axs = plt.subplots(1, 2, figsize=(12, 4.8), dpi=150, sharey=True)
fig.patch.set_facecolor(SURFACE)
for ax, sc, lab in zip(axs, ("A", "B"), ("Scenario A: D after escape = D at the shock",
                                         "Scenario B: D after escape = 100 × D at the shock")):
    style(ax)
    te, ed = T.edil_curve(sc)
    edil = np.exp(np.interp(np.log(T.t), np.log(te), np.log(ed), left=np.nan, right=np.nan))
    ax.fill_between(T.t, 1, T.Emax, color=BLUE, alpha=0.12, lw=0)
    upper = np.where(np.isfinite(edil), np.minimum(edil, envelope), envelope)
    ax.fill_between(T.t, T.Emax, upper, where=T.t > T.t[T.i_pk], color=ORANGE, alpha=0.16, lw=0)
    ax.fill_between(T.t, upper, envelope, where=np.isfinite(edil), color=AQUA, alpha=0.18, lw=0)
    ax.plot(T.t, T.Emax, color=BLUE, lw=2)
    ax.plot(T.t, np.where(np.isfinite(edil), edil, np.nan), color=INK2, lw=1.8, ls=(0, (5, 3)))
    ax.plot(T.t, envelope, color=MUTED, lw=1)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(30, 1e5)
    ax.set_ylim(1, 1e7)
    ax.set_title(lab, loc="left", fontsize=10)
    ax.set_xlabel("SNR age t (yr)")
    ax.axvline(T.T_SED, color=MUTED, lw=0.8, ls=":")
    ax.axvline(T.T_SP, color=MUTED, lw=0.8, ls=":")
    ax.text(T.T_SED * 1.08, 2, "t$_{\\rm Sed}$", color=MUTED)
    ax.text(T.T_SP * 1.08, 2, "t$_{\\rm sp}$", color=MUTED)
    ax.text(60, 30, "confined\n(E < E$_{\\max}$)", color=BLUE, fontsize=9)
    ax.text(70, 3e6, "never accelerated (above peak E$_{\\max}$)", color=MUTED, fontsize=8.5)
    j = np.searchsorted(T.t, 2.5e3)
    ax.annotate("E$_{\\max}$(t) = E$_{\\rm br}$(t)", (T.t[j], T.Emax[j]), xytext=(150, 3e3), color=BLUE,
                arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.7))
    if sc == "A":
        ax.text(4e3, 2.5e4, "escaped,\nstill inside", color=ORANGE, fontsize=9, weight="bold")
        ax.text(2.2e4, 1.6e5, "diluted", color="#127a55", fontsize=9, weight="bold")
        k = np.nanargmin(np.abs(np.log(edil / 1.2e5)))
        ax.annotate("E$_{\\rm dil}$(t)", (T.t[k], edil[k]), xytext=(1.2e3, 6e5), color=INK2,
                    arrowprops=dict(arrowstyle="-", color=INK2, lw=0.7))
        # t_dil reading for one energy
        e0 = 1.2e5
        ax.annotate("", xy=(T.t[k], e0), xytext=(T.t[T.i_pk] * 3, e0),
                    arrowprops=dict(arrowstyle="->", color=INK, lw=1))
        ax.text(T.t[T.i_pk] * 3, e0 * 0.55, "t$_{\\rm dil}$(E): read E$_{\\rm dil}$(t) sideways", fontsize=8, color=INK)
    else:
        ax.text(4e3, 3e4, "diluted almost\nimmediately after escape", color="#127a55", fontsize=9, weight="bold")
        ax.text(3e4, 3e2, "E$_{\\rm dil}$ ≈ E$_{\\max}$", color=INK2, fontsize=9)
axs[0].set_ylabel("proton energy E (GeV)")
fig.text(0.01, 0.01, "Toy model (scripts/toy_escape_model.py): R ∝ t$^m$, m = 0.8 → 0.4 → 0.25; D$_{\\rm sh}$ = 10$^{25}$ "
         "(E/10 GeV)$^{0.5}$ cm²/s; E$_{\\max}$ from D$_{\\rm sh}$(E$_{\\max}$) = m²R²/[8(1−m)t]; E$_{\\rm dil}$: half of the escaped "
         "particles of that energy have left the sphere R(t). Illustrative, not a fit.", fontsize=7.5, color=MUTED)
fig.subplots_adjust(left=0.06, right=0.99, top=0.92, bottom=0.15, wspace=0.05)
fig.savefig(out / "fig3_E_t_plane.png", facecolor=SURFACE)
plt.close(fig)

# ---------------------------------------------------------------- fig 4: spectra vs time
ages = [300, 1e3, 3e3, 1e4, 3e4]
fig, axs = plt.subplots(2, 2, figsize=(12, 8.2), dpi=150, sharex=True, sharey=True)
fig.patch.set_facecolor(SURFACE)
rows = [("pressure", "injection ∝ ram pressure (standard)"), ("mass", "injection ∝ swept-up mass (variant)")]
cols = [("A", "scenario A: D$_{\\rm out}$ = D$_{\\rm sh}$"), ("B", "scenario B: D$_{\\rm out}$ = 100 D$_{\\rm sh}$")]
for i, (inj, rl) in enumerate(rows):
    for jx, (sc, cl) in enumerate(cols):
        ax = axs[i, jx]
        style(ax)
        curves = [(age, c) + T.spectrum(age, inj, sc) for age, c in zip(ages, RAMP)]
        top = max(np.nanmax(cv[2]) for cv in curves)
        for age, c, y, fin, em in curves:
            y = np.where(y > 0, y / top, np.nan)
            ax.plot(T.E, y, color=c, lw=1.8)
            ye = np.interp(np.log(em), np.log(T.E), np.nan_to_num(y))
            ax.plot([em], [ye], "o", ms=6, color=c, mec=SURFACE, mew=1.5)
            lab = f"{age/1e3:g} kyr" if age >= 1e3 else f"{age:g} yr"
            ok = np.isfinite(y)
            ax.text(T.E[ok][0] * 1.3, y[ok][0] * 1.08, lab, color=INK2, fontsize=7.5)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_ylim(1e-5, 3)
        ax.set_xlim(1, 1e6)
        ax.set_title(f"{cl}  ·  {rl}", loc="left", fontsize=9.5)
        if jx == 0:
            ax.set_ylabel("E² N(E) inside R(t)  (arb.)")
        if i == 1:
            ax.set_xlabel("proton energy E (GeV)")
fig.text(0.01, 0.005, "Dots mark E$_{\\max}$(t) (where particles start to escape). Ages light → dark: 0.3, 1, 3, 10, "
         "30 kyr. Each panel normalised to its maximum; s = 2.2, δ = 0.5. "
         "Adiabatic losses ignored. Illustrative, not a fit.", fontsize=7.5, color=MUTED)
fig.subplots_adjust(left=0.07, right=0.99, top=0.95, bottom=0.07, wspace=0.04, hspace=0.12)
fig.savefig(out / "fig4_spectra.png", facecolor=SURFACE)
plt.close(fig)
print("wrote figures to", out)
