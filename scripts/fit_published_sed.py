"""Step B (D-023): proton-break fits to PUBLISHED flux points (tables or digitised figures) instead of FL16Y bands.

Model: as D-018/D-019 (pi0 decay, naima Kafexhiu+2014 kernel, SBPL in total proton energy, w = 0.1).
Data: differential points E^2 dN/dE (erg cm^-2 s^-1) at energy E (GeV) with 1-sigma errors.
    error^2 = stat^2 + sys_listed^2 + (SYS_FLOOR * y)^2   (SYS_FLOOR = 0.05 for Fermi points, mimics SysRel)
    upper limits: one-sided penalty ((m - UL)/(0.5 UL))^2 when the model exceeds the limit (CL often unstated)
Sampler: emcee, 40 walkers x 8000 steps.

Datasets are defined in DATASETS below; each reads CSVs from results/published_seds/.
Usage (naima env):
    python -I scripts/fit_published_sed.py results/IC443_dilution/pion_kernel.npz results/published_seds
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_catalogue_sed import summarise  # noqa: E402

MEV_ERG = 1.602e-6
SYS_FLOOR = 0.05
BOUNDS = dict(s1=(1.5, 3.5), ds=(0.0, 3.0), lEb=(0.3, 5.0))


def read_table_s3(path):
    pts = []
    for r in csv.DictReader(l for l in open(path) if not l.startswith("#")):
        a, b = float(r["logE_lo"]), float(r["logE_hi"])
        E = 10 ** (0.5 * (a + b))                              # MeV, log-centre of the bin
        y = E * E * float(r["dnde"]) * MEV_ERG                 # erg cm^-2 s^-1
        if r["ul"] == "1":
            pts.append(dict(E=E / 1e3, y=y, err=None, ul=True, set="Fermi"))
        else:
            e = E * E * float(r["dnde_err"]) * MEV_ERG
            pts.append(dict(E=E / 1e3, y=y, err=np.hypot(e, SYS_FLOOR * y), ul=False, set="Fermi"))
    return pts


def read_e2dnde_tev(path, label):
    pts = []
    for r in csv.DictReader(l for l in open(path) if not l.startswith("#")):
        E = float(r["E_TeV"]) * 1e3
        y = float(r["e2dnde"]) * 1.602                         # TeV -> erg
        if r["ul"] == "1":
            pts.append(dict(E=E, y=y, err=None, ul=True, set=label))
        else:
            pts.append(dict(E=E, y=y, err=np.hypot(float(r["err_stat"]), float(r["err_sys"])) * 1.602,
                            ul=False, set=label))
    return pts


DATASETS = {
    "IC 443 | Fermi 16.5 yr (LHAASO 2025 Table S3)": lambda d: read_table_s3(d / "IC443_LHAASO2025_TableS3_fermi.csv"),
    "IC 443 | Fermi Table S3 + LHAASO C0 (Table S2)": lambda d: read_table_s3(d / "IC443_LHAASO2025_TableS3_fermi.csv")
    + read_e2dnde_tev(d / "IC443_LHAASO2025_TableS2_C0.csv", "LHAASO C0"),
}


class PointModel:
    def __init__(self, K, EP, EG, pts):
        self.K, self.EP, self.lx = K, EP, np.log10(EG)
        self.pts = pts
        self.lE = np.log10([p["E"] for p in pts])
        self.y = np.array([p["y"] for p in pts])
        self.err = np.array([p["err"] if p["err"] else 0.0 for p in pts])
        self.ul = np.array([p["ul"] for p in pts])

    def shape(self, q):
        x = self.EP / 10 ** q[2]
        return x ** -q[0] * (1 + x ** (q[1] / 0.1)) ** -0.1

    def model(self, q):
        f = 10 ** q[3] * (self.K @ self.shape(q))
        return 10 ** np.interp(self.lE, self.lx, np.log10(np.maximum(f, 1e-300)))

    def chi2(self, q):
        m = self.model(q)
        c = np.where(self.ul, np.where(m > self.y, ((m - self.y) / (0.5 * self.y)) ** 2, 0.0),
                     ((m - self.y) / np.where(self.err > 0, self.err, 1.0)) ** 2)
        return float(c.sum())

    def A_guess(self, q):
        g = 10 ** np.interp(self.lE, self.lx, np.log10(np.maximum(self.K @ self.shape(q), 1e-300)))
        u = ~self.ul
        return np.log10(np.sum(g[u] * self.y[u] / self.err[u] ** 2) / np.sum(g[u] ** 2 / self.err[u] ** 2))


def ok(q):
    return all(BOUNDS[k][0] < v < BOUNDS[k][1] for k, v in zip(("s1", "ds", "lEb"), q[:3]))


def best(M, nobreak=False):
    if nobreak:
        f = lambda q: M.chi2([q[0], 0.0, 1.0, q[1]]) if 1.5 < q[0] < 3.5 else 1e12
        st = min(([s, M.A_guess([s, 0, 1])] for s in np.arange(1.6, 3.4, 0.02)), key=f)
        r = minimize(f, st, method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-6, maxiter=4000))
        return [r.x[0], 0.0, 1.0, r.x[1]], r.fun
    f = lambda q: M.chi2(q) if ok(q) else 1e12
    st = sorted(([s, d, l, M.A_guess([s, d, l])] for s in (1.8, 2.1, 2.4, 2.7) for d in (0.3, 0.8, 1.5)
                 for l in (0.7, 1.3, 2.0, 2.7, 3.5)), key=f)[:4]
    r = min((minimize(f, s0, method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-6, maxiter=10000))
             for s0 in st), key=lambda z: z.fun)
    return list(r.x), r.fun


def main(kernel_path, outdir):
    import emcee
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    out = Path(outdir)
    kz = np.load(kernel_path)
    K, EP, EG = kz["K"], kz["EP"], kz["EG"]
    res = {}
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    for i, (name, loader) in enumerate(DATASETS.items()):
        pts = loader(out)
        M = PointModel(K, EP, EG, pts)
        q, c = best(M)
        qn, cn = best(M, nobreak=True)
        rng = np.random.default_rng(3)
        nw = 40
        st = np.array(q) + 1e-3 * rng.standard_normal((nw, 4))
        sm = emcee.EnsembleSampler(nw, 4, lambda z: -0.5 * M.chi2(z) if ok(z) else -np.inf)
        sm.run_mcmc(st, 8000, progress=False)
        ch = sm.get_chain(discard=2000, thin=10, flat=True)
        tau = float(np.max(sm.get_autocorr_time(tol=0)))
        n = int((~M.ul).sum())
        res[name] = dict(best=dict(s1=q[0], ds=q[1], Eb=10 ** q[2], chi2=c, ndata=n, ndof=n - 4),
                         nobreak_chi2=cn, dchi2=cn - c, tau=tau,
                         post={k: summarise(v) for k, v in dict(log10_Eb=ch[:, 2], s1=ch[:, 0], ds=ch[:, 1]).items()})
        P = res[name]["post"]
        print(f"{name}: Eb={10**P['log10_Eb']['median']:.3g} (68% {10**P['log10_Eb']['p16']:.3g}-{10**P['log10_Eb']['p84']:.3g}; "
              f"95% {10**P['log10_Eb']['p2_5']:.3g}-{10**P['log10_Eb']['p97_5']:.3g}) GeV, ds={P['ds']['median']:.2f} "
              f"({P['ds']['p2_5']:.2f}-{P['ds']['p97_5']:.2f}), s1={P['s1']['median']:.2f}, chi2={c:.1f}/{n-4}, dchi2={cn-c:.1f}, tau={tau:.0f}")
        ax = axes[i]
        for setname, mk in (("Fermi", "o"), ("LHAASO C0", "s")):
            sel = [p for p in pts if p["set"] == setname]
            if not sel:
                continue
            m = [p for p in sel if not p["ul"]]
            ax.errorbar([p["E"] for p in m], [p["y"] for p in m], yerr=[p["err"] for p in m], fmt=mk, ms=4, label=setname)
            u = [p for p in sel if p["ul"]]
            ax.errorbar([p["E"] for p in u], [p["y"] for p in u], yerr=[0.3 * p["y"] for p in u], uplims=True, fmt="v", color="k")
        f = 10 ** q[3] * (K @ M.shape(q))
        ax.plot(EG, f, label=f"SBPL: E_b={10**q[2]:.0f} GeV, Δs={q[1]:.2f}")
        ax.set(xscale="log", yscale="log", xlim=(0.04, 2e5), ylim=(1e-14, 3e-10), title=name, xlabel="E_γ [GeV]",
               ylabel="E² dN/dE [erg cm⁻² s⁻¹]")
        ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "fits_published_IC443.png", dpi=120)
    json.dump(res, open(out / "fits_published.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    main(*sys.argv[1:3])
