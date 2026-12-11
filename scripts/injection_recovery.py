"""Injection-recovery test for remnants with no detected break (status 'no break' or 'faint'; D-021).

For each remnant and each template:
    W44-like   : delta_s = 1.5
    IC443-like : delta_s = 0.8
inject a smoothly broken proton spectrum (w = 0.1) with
    s2 = the remnant's fitted no-break index (what we see above the putative break), s1 = s2 - delta_s,
    E_b on a grid of proton energies,
normalised to the remnant's FL16Y band fluxes (least squares), then simulate N_REAL data sets:
    each band gets the remnant's own relative errors (stat + SysRel); measured bands are drawn from a Gaussian
    (asymmetric as in the data); bands that are upper limits in the real data stay upper limits with the same
    relative Unc+ and a drawn value F = max(model + noise, 0).
Each simulated set is fitted with and without a break (same likelihood as D-018/D-019); detected if dchi2 >= 4
(the screening threshold).
Output per remnant: P_det(E_b) per template, and a class:
    'break excluded'  : P_det >= 0.9 for the W44-like template over at least 0.5 dex of E_b (range reported)
    'weakly limited'  : only the W44-like template, P_det >= 0.68 over >= 0.5 dex
    'undetectable'    : otherwise
The real data showed no break, so 'excluded' means: a W44-like break in that E_b range would have been detected
in >= 90% of realisations.

Usage (naima env):
    python -I scripts/injection_recovery.py fermi/gll_psc_v41.fit results/IC443_dilution/pion_kernel.npz \
        results/screening
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fit_catalogue_tev import Joint  # noqa: E402
from validate_catalogue_sed import SYSREL, read_fermi  # noqa: E402

TEMPLATES = {"W44-like": 1.5, "IC443-like": 0.8}
EB_GRID = [3.0, 5.0, 10.0, 20.0, 30.0, 50.0, 100.0, 200.0, 300.0, 500.0, 1000.0]
N_REAL = 100
SEED = 7


def shape(EP, s1, ds, Eb):
    x = EP / Eb
    return x ** -s1 * (1 + x ** (ds / 0.1)) ** -0.1


def fit_dchi2(J):
    """chi2(no break) - chi2(break) with fast, robust minimisation over (s1, ds, lEb, lA)."""
    def c_nb(q):
        return J.chi2([q[0], 0.0, 1.0, q[1]]) if 1.5 < q[0] < 3.5 else 1e12
    s_grid = np.arange(1.6, 3.4, 0.1)
    starts = sorted(([s, J.A_guess([s, 0.0, 1.0])] for s in s_grid), key=c_nb)[:2]
    nb = min(minimize(c_nb, s0, method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-4)).fun for s0 in starts)

    def c_b(q):
        ok = 1.5 < q[0] < 3.5 and 0 <= q[1] < 3 and 0.3 < q[2] < 5
        return J.chi2(q) if ok else 1e12
    starts = []
    for s in (1.8, 2.2, 2.6):
        for d in (0.5, 1.2):
            for l in (0.7, 1.3, 2.0, 2.7, 3.4):
                starts.append([s, d, l, J.A_guess([s, d, l])])
    starts = sorted(starts, key=c_b)[:3]
    b = min(minimize(c_b, s0, method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-4, maxiter=3000)).fun
            for s0 in starts)
    return nb - min(b, nb)


def run_one(args):
    green, fermi, s_obs, fits_path, kernel_path, seed = args
    kz = np.load(kernel_path)
    K, EP, EG = kz["K"], kz["EP"], kz["EG"]
    src = read_fermi(fits_path, fermi)
    rng = np.random.default_rng(seed)
    F, ul = src["F"], src["ul"]
    rlo = np.where(ul, np.nan, src["lo_err"] / F)
    rhi = src["hi_err"] / np.where(F > 0, F, np.nan)
    out = {}
    Jreal = Joint(K, EP, EG, src, [], [])
    # observed slope = best no-break index on the real data (overrides the screening estimate)
    cnb = lambda q: Jreal.chi2([q[0], 0.0, 1.0, q[1]]) if 1.5 < q[0] < 3.5 else 1e12
    st = min(([s, Jreal.A_guess([s, 0.0, 1.0])] for s in np.arange(1.6, 3.4, 0.05)), key=cnb)
    s_obs = float(minimize(cnb, st, method="Nelder-Mead").x[0])
    for tname, ds in TEMPLATES.items():
        pdet = []
        for Eb in EB_GRID:
            s2 = s_obs
            s1 = max(s2 - ds, 1.0)
            g = Jreal.Mb @ shape(EP, s1, s2 - s1, Eb)
            m = ~ul
            A = np.sum(g[m] * F[m] / src["hi_err"][m] ** 2) / np.sum(g[m] ** 2 / src["hi_err"][m] ** 2)
            mod = A * g
            hits = 0
            for _ in range(N_REAL):
                sim = dict(src)
                lo_abs = np.where(ul, np.nan, np.nan_to_num(rlo) * mod)
                hi_abs = np.nan_to_num(rhi, nan=1.0) * mod
                tot_lo = np.sqrt(np.nan_to_num(lo_abs) ** 2 + (SYSREL * mod) ** 2)
                tot_hi = np.sqrt(hi_abs ** 2 + (SYSREL * mod) ** 2)
                z = rng.standard_normal(8)
                Fs = mod + np.where(z > 0, z * tot_hi, z * tot_lo)
                Fs = np.where(ul, np.maximum(mod + z * hi_abs, 0.0), np.maximum(Fs, 1e-3 * mod))
                sim["F"] = Fs
                sim["lo_err"] = np.where(ul, np.nan, np.nan_to_num(rlo) * Fs)
                sim["hi_err"] = np.where(ul, hi_abs, np.nan_to_num(rhi, nan=1.0) * Fs)
                J = Joint(K, EP, EG, sim, [], [])
                if fit_dchi2(J) >= 4:
                    hits += 1
            pdet.append(hits / N_REAL)
        out[tname] = pdet

    def span(p, thr):
        ok = [Eb for Eb, v in zip(EB_GRID, p) if v >= thr]
        return (min(ok), max(ok)) if ok else None
    w90 = span(out["W44-like"], 0.9)
    w68 = span(out["W44-like"], 0.68)
    if w90 and np.log10(w90[1] / w90[0]) >= 0.5:
        cls = "break excluded"
    elif w68 and np.log10(w68[1] / w68[0]) >= 0.5:
        cls = "weakly limited"
    else:
        cls = "undetectable"
    return dict(green=green, fermi=fermi, s_obs=s_obs, pdet=out, Eb_grid=EB_GRID, cls=cls,
                excluded_W44_90=w90, excluded_IC443_90=span(out["IC443-like"], 0.9))


def main(fits_path, kernel_path, outdir):
    out = Path(outdir)
    scr = json.load(open(out / "screening.json"))
    jobs = []
    for i, r in enumerate(scr["results"]):
        if r["status"] in ("no break", "faint") and r.get("fermi"):
            # observed index without a break: refit quickly via the no-break grid of the screening
            s_obs = r["s1_med"] if r["status"] == "no break" else r["s1_med"] + r["ds_med"]
            jobs.append((r["green_name"], r["fermi"], float(s_obs), fits_path, kernel_path, SEED + i))
    print(len(jobs), "remnants")
    with Pool(6) as pool:
        res = pool.map(run_one, jobs)
    json.dump(dict(templates=TEMPLATES, Eb_grid=EB_GRID, n_real=N_REAL, results=res),
              open(out / "injection_recovery.json", "w"), indent=1, default=float)
    for r in res:
        print(f"{r['green']:12s} s={r['s_obs']:.2f} {r['cls']:15s} W44 {r['pdet']['W44-like']} IC443 {r['pdet']['IC443-like']}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
