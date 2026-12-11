"""Proton-break fits from FL16Y band fluxes, optionally joined with published TeV spectra (D-017 measurement layer).

Same model as scripts/validate_catalogue_sed.py (D-018): pi0 decay (naima Kafexhiu+2014 kernel) from a smoothly
broken power law in total proton energy, N = A (E/Eb)^-s1 [1 + (E/Eb)^(ds/w)]^-w, w = 0.1.
Here A is a free parameter (needed once TeV terms enter), so the sampled vector is (s1, ds, log10 Eb, log10 A).

TeV terms (tables results/catalogue_tev_fits/tev_<src>.csv; status of every number recorded in the table):
    use_as = points : published power law -> (i) dN/dE at E0 with error sqrt((dN0/N0)^2 + XCAL^2),
                      (ii) mean model photon index over [Emin, Emax] vs the published index (+- its error)
    use_as = index  : only (ii)
    use_as = point  : a single published flux point dN/dE(E0) +- err (XCAL added in quadrature)
Variants per source:
    "Fermi only"           FL16Y bands only
    "Fermi+TeV"            bands + all TeV terms
    "Fermi+TeV shape"      bands + TeV index terms only (TeV normalisations dropped: guards against region
                           mismatch between the Fermi template and the TeV source, and cross-calibration)
Ignored: correlations between the normalisation and index of a published power law; TeV/Fermi region mismatch
(except through the "shape" variant); any second break or cutoff above the fitted range.

Usage (naima env):
    python -I scripts/fit_catalogue_tev.py fermi/gll_psc_v41.fit results/IC443_dilution/pion_kernel.npz \
        results/catalogue_tev_fits
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, str(Path(__file__).resolve().parent))      # own scripts dir (python -I drops it)
from validate_catalogue_sed import HI, LO, SYSREL, band_matrix, read_fermi, summarise  # noqa: E402

W = 0.1
XCAL = 0.20
TEV_ERG = 1.602
BOUNDS = dict(s1=(1.5, 3.5), ds=(0.0, 3.0), lEb=(0.3, 5.0))

SOURCES = {
    "IC 443": dict(fermi="FL16Y J0617.2+2234e", tev="tev_IC443.csv"),
    "W 51C": dict(fermi="FL16Y J1923.2+1408e", tev="tev_W51C.csv"),
    "W 28": dict(fermi="FL16Y J1801.3-2326e", tev="tev_W28.csv"),
    # step A (2026-12-11, D-022)
    "W 49B": dict(fermi="FL16Y J1911.0+0905", tev="tev_W49B.csv"),
    "G349.7+0.2": dict(fermi="FL16Y J1718.0-3726", tev="tev_G349.csv"),
    "CTB 37A": dict(fermi="FL16Y J1714.4-3830", tev="tev_CTB37A.csv"),
    "G359.1-0.5": dict(fermi="FL16Y J1745.8-3028e", tev="tev_G359.csv"),
    "W 41": dict(fermi="FL16Y J1834.5-0846e", tev="tev_W41.csv"),
}
# Comparison values. Suzuki+2022 Table 3 gamma-ray breaks (read from literature/Suzuki_etal_2022.pdf, 2-sigma ranges)
# are shown at 10 x E_gamma,br as an APPROXIMATE proton energy. Others: status as given.
REFERENCE = {
    "IC 443": [dict(ref="Ackermann+2013", Ep=239.0, status="partly confirmed (secondary summary)"),
               dict(ref="Abdo+2010", Ep=69.0, status="web-search snippet, unverified"),
               dict(ref="Suzuki+2022 (10×Eγ)", Ep=81.0, lo=44.0, hi=240.0, status="Table 3: Eγ,br 8.1 (4.4-24) GeV")],
    "W 51C": [dict(ref="Suzuki+2022 (10×Eγ)", Ep=35.0, lo=24.0, hi=79.0, status="Table 3: Eγ,br 3.5 (2.4-7.9) GeV"),
              dict(ref="DS-007 table", Ep=180.0, status="unreferenced in the table, cited to LHAASO Cao+24; unit unclear")],
    "W 28": [dict(ref="Suzuki+2022 (10×Eγ)", Ep=230.0, lo=12.0, hi=5300.0,
                  status="Table 3: Eγ,br 23 (1.2-530) GeV; their Γlow 2.71 > Γhigh 2.50 (a hardening)"),
             dict(ref="DS-007 table", Ep=12.0, status="unreferenced in the table")],
    "W 49B": [dict(ref="HESS 2018 joint (10×Eγ)", Ep=84.0, status="Fermi+HESS gamma-ray break 8.4 (+2.2/-2.5) GeV, paper Table 1")],
    "G349.7+0.2": [dict(ref="HESS 2015 Fermi (10×Eγ)", Ep=550.0, status="Fermi gamma-ray break 55 (+70/-30) GeV, paper abstract")],
    "CTB 37A": [],
    "G359.1-0.5": [],
    "W 41": [],
}


def read_tev(path):
    pts, idx = [], []
    for r in csv.DictReader(open(path, encoding="utf-8")):
        kind = r.get("use_as", "points")
        E0 = float(r["E0_TeV"])
        if kind in ("points", "point"):
            N0, dN = float(r["N0_per_TeV_cm2_s"]), float(r["N0_err"])
            y = N0 * E0**2 * TEV_ERG                                   # E^2 dN/dE, erg cm^-2 s^-1
            pts.append(dict(inst=r["instrument"], E=E0 * 1e3, y=y, err=y * np.hypot(dN / N0, XCAL)))
        if kind in ("points", "index"):
            idx.append(dict(inst=r["instrument"], Elo=float(r["Emin_TeV"]) * 1e3, Ehi=float(r["Emax_TeV"]) * 1e3,
                            g=float(r["index"]), dg=float(r["index_err"])))
    return pts, idx


class Joint:
    def __init__(self, K, EP, EG, src, pts, idx):
        self.K, self.EP, self.lx = K, EP, np.log10(EG)
        self.Mb = band_matrix(EG) @ K
        self.src, self.pts, self.idx = src, pts, idx
        self.n = 8 + len(pts) + len(idx)

    def shape(self, p):
        x = self.EP / 10 ** p[2]
        return x ** -p[0] * (1 + x ** (p[1] / W)) ** -W

    def chi2(self, q):
        s1, ds, lEb, lA = q
        sh = self.shape(q)
        A = 10**lA
        s = self.src
        m = A * (self.Mb @ sh)
        F = s["F"]
        err = np.sqrt(np.where(m > F, s["hi_err"], s["lo_err"]) ** 2 + (SYSREL * F) ** 2)
        c = np.where(s["ul"], np.where(m > F, ((m - F) / s["hi_err"]) ** 2, 0.0), ((m - F) / err) ** 2).sum()
        if self.pts or self.idx:
            f = A * (self.K @ sh)
            lf = np.log10(np.maximum(f, 1e-300))
            for p in self.pts:
                mod = 10 ** np.interp(np.log10(p["E"]), self.lx, lf)
                c += ((mod - p["y"]) / p["err"]) ** 2
            for t in self.idx:
                y1, y2 = (np.interp(np.log10(E), self.lx, lf) for E in (t["Elo"], t["Ehi"]))
                gm = 2 - (y2 - y1) / np.log10(t["Ehi"] / t["Elo"])
                c += ((gm - t["g"]) / t["dg"]) ** 2
        return float(c)

    def A_guess(self, p):
        g = self.Mb @ self.shape(p)
        s = self.src
        u = ~s["ul"]
        return np.log10(np.sum(g[u] * s["F"][u] / s["hi_err"][u] ** 2) / np.sum(g[u] ** 2 / s["hi_err"][u] ** 2))


def ok(q):
    return all(BOUNDS[k][0] < v < BOUNDS[k][1] for k, v in zip(("s1", "ds", "lEb"), q[:3]))


def best(J, fix_lEb=None):
    def obj(q):
        qq = list(q[:2]) + [fix_lEb] + [q[2]] if fix_lEb is not None else q
        return J.chi2(qq) if ok(qq) else 1e12
    starts = []
    for s in (1.8, 2.1, 2.4, 2.7):
        for d in (0.3, 0.8, 1.5):
            for l in ((fix_lEb,) if fix_lEb is not None else (0.7, 1.3, 2.0, 2.7, 3.5)):
                lA = J.A_guess([s, d, l])
                starts.append([s, d, lA] if fix_lEb is not None else [s, d, l, lA])
    starts = sorted(starts, key=obj)[:4]
    r = min((minimize(obj, s0, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-5, maxiter=8000))
             for s0 in starts), key=lambda z: z.fun)
    q = list(r.x[:2]) + [fix_lEb] + [r.x[2]] if fix_lEb is not None else list(r.x)
    return q, float(r.fun)


def mcmc(J, q0, nsteps=5000, seed=2):
    import emcee
    rng = np.random.default_rng(seed)
    nw = 40
    lnp = lambda q: -0.5 * J.chi2(q) if ok(q) else -np.inf
    st = np.array(q0) + 1e-2 * rng.standard_normal((nw, 4))
    for k in range(nw):
        while not ok(st[k]):
            st[k] = np.array(q0) + 1e-2 * rng.standard_normal(4)
    sm = emcee.EnsembleSampler(nw, 4, lnp)
    sm.run_mcmc(st, nsteps, progress=False)
    tau = float(np.max(sm.get_autocorr_time(tol=0)))
    return sm.get_chain(discard=nsteps // 4, thin=10, flat=True), tau, float(np.mean(sm.acceptance_fraction))


def main(fits_path, kernel_path, outdir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    out = Path(outdir)
    kz = np.load(kernel_path)
    K, EP, EG = kz["K"], kz["EP"], kz["EG"]
    rows, summary = [], {}
    fig, axes = plt.subplots(len(SOURCES), 3, figsize=(15, 4.6 * len(SOURCES)))
    for i, (label, cfg) in enumerate(SOURCES.items()):
        src = read_fermi(fits_path, cfg["fermi"])
        pts, idx = read_tev(out / cfg["tev"])
        variants = {"Fermi only": ([], []), "Fermi+TeV": (pts, idx)}
        if idx:
            variants["Fermi+TeV shape"] = ([], idx)
        res = dict(fermi=cfg["fermi"], sqrt_ts=src["sqrt_ts"].round(2).tolist(), tev_table=cfg["tev"], runs={})
        chains, fits = {}, {}
        for vn, (pp, ii) in variants.items():
            J = Joint(K, EP, EG, src, pp, ii)
            q, c = best(J)
            ch, tau, acc = mcmc(J, q)
            chains[vn], fits[vn] = ch, (J, q)
            # no-break comparison: ds -> 0
            c_pl = min(J.chi2([s, 0.0, 1.0, J.A_guess([s, 0.0, 1.0]) + dl])
                       for s in np.arange(1.8, 3.3, 0.01) for dl in np.arange(-0.3, 0.31, 0.02))
            lgrid = np.arange(0.4, 4.61, 0.1)
            prof = [best(J, fix_lEb=l)[1] for l in lgrid]
            pe = np.array(prof) - min(prof)
            d = dict(best=dict(s1=q[0], ds=q[1], Eb_GeV=10 ** q[2], chi2=c, ndata=J.n, ndof=J.n - 4,
                               dchi2_vs_nobreak=c_pl - c),
                     post={k: summarise(v) for k, v in
                           dict(log10_Eb=ch[:, 2], s1=ch[:, 0], ds=ch[:, 1], s2=ch[:, 0] + ch[:, 1]).items()},
                     profile=dict(log10_Eb=lgrid.tolist(), dchi2=pe.tolist(),
                                  Eb_1sig=[10 ** lgrid[pe < 1].min(), 10 ** lgrid[pe < 1].max()],
                                  Eb_2sig=[10 ** lgrid[pe < 4].min(), 10 ** lgrid[pe < 4].max()]),
                     mcmc=dict(tau_max=tau, acceptance=acc, n=int(ch.shape[0])))
            res["runs"][vn] = d
            P = d["post"]
            rows.append([label, vn, f"{10**q[2]:.3g}", f"{10**P['log10_Eb']['p16']:.3g}", f"{10**P['log10_Eb']['median']:.3g}",
                         f"{10**P['log10_Eb']['p84']:.3g}", f"{10**P['log10_Eb']['p2_5']:.3g}", f"{10**P['log10_Eb']['p97_5']:.3g}",
                         f"{P['s1']['median']:.2f}", f"{P['s2']['median']:.2f}", f"{P['ds']['median']:.2f}",
                         f"{P['ds']['p2_5']:.2f}", f"{P['ds']['p97_5']:.2f}", f"{c:.2f}/{J.n - 4}", f"{c_pl - c:.1f}",
                         f"{tau:.0f}"])
            axes[i, 1].plot(10**lgrid, pe, label=vn)
        summary[label] = res

        # SED panel
        ax = axes[i, 0]
        Ec = np.sqrt(LO * HI)
        meas = ~src["ul"]
        y = src["nufnu"]
        rl = np.sqrt((src["lo_err"] / src["F"]) ** 2 + SYSREL**2)
        rh = np.sqrt((src["hi_err"] / src["F"]) ** 2 + SYSREL**2)
        ax.errorbar(Ec[meas], y[meas], yerr=[y[meas] * np.minimum(rl[meas], 0.95), y[meas] * rh[meas]],
                    xerr=[Ec[meas] - LO[meas], HI[meas] - Ec[meas]], fmt="o", color="k", label="FL16Y bands")
        if src["ul"].any():
            yul = (src["F"] + 2 * src["hi_err"]) / src["F"] * y
            ax.errorbar(Ec[src["ul"]], yul[src["ul"]], yerr=0.3 * yul[src["ul"]], uplims=True, fmt="v", color="k")
        for p in pts:
            ax.errorbar(p["E"], p["y"], yerr=p["err"], fmt="s", ms=5, label=f"{p['inst']} (norm.)")
        for t in idx:
            ax.axvspan(t["Elo"], t["Ehi"], color="0.85", alpha=0.4, lw=0)
        for vn, col in zip(fits, ("C0", "C1", "C2")):
            J, q = fits[vn]
            ax.plot(EG, 10 ** q[3] * (K @ J.shape(q)), color=col, label=f"{vn}: E_b={10**q[2]:.0f} GeV")
        ax.set(xscale="log", yscale="log", xlim=(0.04, 3e4), ylim=(y[meas].min() * 0.01, y.max() * 4),
               xlabel="E_γ [GeV]", ylabel="E² dN/dE [erg cm⁻² s⁻¹]", title=f"{label} ({cfg['fermi']})")
        ax.legend(fontsize=7)
        ax = axes[i, 1]
        for ref in REFERENCE[label]:
            ax.axvline(ref["Ep"], color="0.5", ls="--", lw=0.8)
            ax.text(ref["Ep"], 9.6, ref["ref"], rotation=90, fontsize=7, va="top")
        ax.axhline(1, color="0.7", lw=0.6)
        ax.axhline(4, color="0.7", lw=0.6)
        ax.set(xscale="log", ylim=(0, 10), xlabel="proton break E_p,br [GeV]", ylabel="Δχ² (profile)",
               title="Profile over E_p,br (grey dashed: published, see table)")
        ax.legend(fontsize=7)
        ax = axes[i, 2]
        for vn, col in zip(chains, ("C0", "C1", "C2")):
            ch = chains[vn]
            ax.scatter(10 ** ch[::4, 2], ch[::4, 1], s=1, alpha=0.15, color=col, label=vn)
        ax.set(xscale="log", xlabel="proton break E_p,br [GeV]", ylabel="Δs = s2 − s1", ylim=(0, 3),
               title="Posterior samples")
        ax.legend(fontsize=7, markerscale=8)
    fig.tight_layout()
    fig.savefig(out / "fits_catalogue_tev.png", dpi=120)
    hdr = ["source", "variant", "Eb_best", "Eb_p16", "Eb_med", "Eb_p84", "Eb_p2.5", "Eb_p97.5", "s1_med", "s2_med",
           "ds_med", "ds_p2.5", "ds_p97.5", "chi2/ndof", "dchi2_vs_nobreak", "tau_max"]
    with open(out / "fits.csv", "w") as fh:
        fh.write(",".join(hdr) + "\n")
        for r in rows:
            fh.write(",".join(r) + "\n")
    summary["reference"] = REFERENCE
    summary["settings"] = dict(w=W, xcal=XCAL, sysrel=SYSREL.tolist(), bounds=BOUNDS, kernel=str(kernel_path),
                               mcmc="emcee 40 walkers x 5000 steps, burn 1/4, thin 10")
    json.dump(summary, open(out / "summary.json", "w"), indent=1, default=float)
    print(",".join(hdr))
    for r in rows:
        print(",".join(r))


if __name__ == "__main__":
    main(*sys.argv[1:4])
