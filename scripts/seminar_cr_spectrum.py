"""Cosmic-ray-only spectrum for seminar slide 3 (2026-12-07).

Data: CRDB exports in data/raw/crdb_2026-12-07/ (DS-018). Only protons and the all-particle spectrum.
Flux is multiplied by E^2.7 so the knee and ankle are visible.
Run: /Users/vdk/miniforge3/bin/python -I scripts/seminar_cr_spectrum.py
"""
import csv, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "data", "raw", "crdb_2026-12-07")
OUT = os.path.join(HERE, "..", "figures", "seminar_2026-12-08", "v2", "fig_cr_only.png")
MP = 0.9382720813
INK, GREY = "#16202F", "#7C8596"
plt.rcParams.update({"font.size": 18, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK,
                     "ytick.color": INK, "text.color": INK, "mathtext.fontset": "cm",
                     "axes.spines.top": False, "axes.spines.right": False})


def load(fname, exp):
    rows = []
    with open(os.path.join(RAW, fname)) as f:
        for r in csv.reader(l for l in f if not l.startswith("#")):
            if len(r) > 10 and r[1] == exp and r[-1].strip() not in ("1",):
                e, y = float(r[3]), float(r[6])
                es = np.hypot(float(r[7]), float(r[9] or 0)) if r[9] else float(r[7])
                rows.append((e, y, es))
    if not rows:
        raise SystemExit(f"no rows for {exp} in {fname}")
    return np.array(rows).T


def to_etot(kind, x, y, dy):
    """Return total energy (GeV) and dN/dE_tot for protons from EK or R axes (Z = A = 1)."""
    if kind == "EK":
        return x + MP, y, dy
    if kind == "R":
        E = np.hypot(x, MP)
        jac = E / x  # dN/dE = dN/dR * dR/dE, dR/dE = E/R
        return E, y * jac, dy * jac
    return x, y, dy


SETS = [  # (file, experiment, axis, label, colour, marker, group)
    ("crdb_H_R.csv", "AMS02 (2011/05-2018/05)", "R", "AMS-02", "#2A62A0", "o", "p"),
    ("crdb_H_EK.csv", "DAMPE (2016/01-2024/12)", "EK", "DAMPE", "#4F8FD0", "s", "p"),
    ("crdb_H_ETOT.csv", "LHAASO-KM2A-WFCTA (2021/10-2022/04) SIBYLL-2.3d", "ETOT", "LHAASO", "#1C3F6B", "D", "p"),
    ("crdb_AllParticles_ETOT.csv", "IceCube + IceTop (2010/06-2013/05) SIBYLL2.1", "ETOT", "IceTop", "#E39A5B", "o", "all"),
    ("crdb_AllParticles_ETOT.csv", "KASCADE-Grande (2003/01-2009/03) QGSJet-II-04", "ETOT", "KASCADE-Grande", "#C9571F", "s", "all"),
    ("crdb_AllParticles_ETOT.csv", "Tunka-133 (2009-2017)", "ETOT", "Tunka-133", "#B86A2E", "^", "all"),
    ("crdb_AllParticles_ETOT.csv", "Telescope Array Hybrid (2008/01-2015/05)", "ETOT", "TA", "#8E3A12", "v", "all"),
    ("crdb_AllParticles_ETOT.csv", "Auger SD750+SD1500 (2014/01-2018/08)", "ETOT", "Auger", "#6B2A0C", "D", "all"),
]


def main():
    fig, ax = plt.subplots(figsize=(11, 7.2))
    for fname, exp, kind, lab, col, mk, grp in SETS:
        x, y, dy = load(fname, exp)
        E, F, dF = to_etot(kind, x, y, dy)
        s = E ** 2.7
        ax.errorbar(E, F * s, yerr=dF * s, fmt=mk, ms=6, color=col, mec=col, ecolor=col, elinewidth=1.2, capsize=0, label=lab)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(10, 1e11); ax.set_ylim(1e3, 9e4)
    ax.set_xlabel("energy  E  (GeV)")
    ax.set_ylabel(r"$E^{2.7}\times$ flux  (GeV$^{1.7}$ m$^{-2}$ s$^{-1}$ sr$^{-1}$)")
    ax.axvspan(10, 4e6, color="#2A62A0", alpha=0.06, lw=0)
    ax.annotate("knee", (4e6, 3.4e4), (2e5, 6.0e4), fontsize=20, color=INK, arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.8))
    ax.annotate("ankle", (5e9, 3.0e3), (1.2e10, 1.2e4), fontsize=20, color=INK, arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.8))
    ax.annotate("proton knee\n(LHAASO)", (3.5e6, 6.5e3), (3e7, 1.6e3), fontsize=15, color="#1C3F6B",
                arrowprops=dict(arrowstyle="-|>", color="#1C3F6B", lw=1.5))
    ax.text(40, 1.55e4, "protons", color="#2A62A0", fontsize=19, weight="bold")
    ax.text(6e7, 3.6e4, "all particles", color="#C9571F", fontsize=19, weight="bold")
    ax.text(15, 7.0e4, "Galactic: supernova remnants?", color="#2A62A0", fontsize=16)
    ax.legend(frameon=False, fontsize=13, ncol=2, loc="lower left", bbox_to_anchor=(0.0, 0.07))
    fig.savefig(OUT, dpi=200, bbox_inches="tight", transparent=True)
    print("written", os.path.abspath(OUT))


if __name__ == "__main__":
    main()
