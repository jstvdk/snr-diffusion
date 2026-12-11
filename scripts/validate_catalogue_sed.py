"""D-012 validation: can FL16Y catalogue band fluxes alone recover the proton break of IC 443 and W 44?

Fits the 8 FL16Y band photon fluxes (50 MeV - 1 TeV) with pi0-decay gamma rays (naima PionDecay, Kafexhiu+2014,
precomputed linear kernel) from a proton spectrum in TOTAL proton energy E (p ~ E above ~10 GeV):

    PL    : N(E) = A E^-s1
    SBPL  : N(E) = A (E/Eb)^-s1 [1 + (E/Eb)^(ds/w)]^-w        (s2 = s1 + ds; w = smoothness, fixed per run)

Likelihood (per band i, photon flux F_i integrated over the band, not nuFnu at the band centre):
    measured band : Gaussian with the asymmetric catalogue error (upper error if model > data, lower otherwise),
                    plus the relative systematic SYSREL[i] in quadrature
    upper limit   : band with NaN lower error. One-sided: penalty ((m - F)/Unc+)^2 only if model m > F
                    (F and Unc+ as given in the catalogue; convention recalled from the 4FGL papers, not verified)
Priors: flat in log10 A, s1 in [1.5, 3.5], ds in [0, 3], log10(Eb/GeV) in [0.3, 5].
Sampler: emcee, 32 walkers. Also a profile chi2 over log10 Eb (s1, ds, A minimised) for each source.

Runs (per source): PL; SBPL w = 0.1 (sharp, main); SBPL w = 0.5 (smooth); SBPL w = 0.1 without the two lowest
bands (E < 300 MeV, the Galactic-diffuse-dominated range).

Usage (naima env):
    python -I scripts/validate_catalogue_sed.py fermi/gll_psc_v41.fit results/IC443_dilution/pion_kernel.npz \
        results/validation_catalogue_sed
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

SOURCES = {
    "IC 443": "FL16Y J0617.2+2234e",
    "W 44": "FL16Y J1855.9+0121e",
}
# Published proton-spectrum fits for comparison. Status per entry; do not cite unverified numbers.
REFERENCE = {
    "IC 443": [
        dict(ref="Ackermann+2013 (Science 339, 807)", Eb=239.0, s1=2.36, s2=3.1,
             status="break ~240 GeV partly confirmed 2026-12-08 (secondary summary); s1, s2 from memory, UNVERIFIED"),
        dict(ref="Abdo+2010 (ApJ 712, 459; LAT IC 443)", Eb=69.0, s1=2.1, s2=2.9,
             status="from a web-search snippet 2026-12-10, UNVERIFIED (different data span and model)"),
    ],
    "W 44": [
        dict(ref="Ackermann+2013 (Science 339, 807)", Eb=22.0, s1=2.36, s2=3.5,
             status="break ~22 GeV partly confirmed 2026-12-08 (secondary summary); s1, s2 from memory, UNVERIFIED"),
        dict(ref="Malkov, Diamond & Sagdeev 2011 (Nat. Commun. 2, 194)", Eb=7.0, s1=2.0, s2=3.0,
             status="E^-2 -> E^-3 at ~7 GeV, verified from the abstract 2026-12-08 (model fit to older LAT data)"),
    ],
}
LO = np.array([50, 100, 300, 1e3, 3e3, 1e4, 3e4, 1e5]) / 1e3     # GeV
HI = np.array([100, 300, 1e3, 3e3, 1e4, 3e4, 1e5, 1e6]) / 1e3
SYSREL = np.array([0.10, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.10])   # same as D-016; to verify vs the FL16Y paper
GEV_ERG = 1.602e-3
BOUNDS = dict(s1=(1.5, 3.5), ds=(0.0, 3.0), lEb=(0.3, 5.0))


def read_fermi(path, name):
    from astropy.io import fits
    d = fits.open(path)[1].data
    i = int(np.where(np.char.strip(d["Source_Name"]) == name)[0][0])
    F, U, ts = (np.array(d[k][i], float) for k in ("Flux_Band", "Unc_Flux_Band", "Sqrt_TS_Band"))
    ul = np.isnan(U[:, 0])
    return dict(name=name, F=F, lo_err=np.abs(U[:, 0]), hi_err=U[:, 1], ul=ul, sqrt_ts=ts,
                nufnu=np.array(d["nuFnu_Band"][i], float),
                LP=dict(index=float(d["LP_Index"][i]), beta=float(d["LP_beta"][i]),
                        EPeak_MeV=float(d["LP_EPeak"][i]), SigCurv=float(d["LP_SigCurv"][i])),
                flags=int(d["Flags"][i]))


def band_matrix(EG):
    """B[j, k]: photon flux in band j = sum_k B[j,k] * (E^2 dN/dE)[k] (erg cm^-2 s^-1) on log grid EG (GeV)."""
    lx = np.log(EG)
    fine = np.linspace(lx[0], lx[-1], 4000)
    B = np.zeros((LO.size, EG.size))
    for j, (a, b) in enumerate(zip(LO, HI)):
        x = fine[(fine >= np.log(a)) & (fine <= np.log(b))]
        x = np.concatenate([[np.log(a)], x, [np.log(b)]])
        w = np.gradient(x)                                      # trapezoid-like weights in ln E
        E = np.exp(x)
        # dN/dE dE = (E^2 dN/dE)/(E GeV_erg) dlnE   [ph cm^-2 s^-1]
        for xi, wi, Ei in zip(x, w, E):
            k = np.searchsorted(lx, xi) - 1
            k = min(max(k, 0), lx.size - 2)
            t = (xi - lx[k]) / (lx[k + 1] - lx[k])
            c = wi / (Ei * GEV_ERG)
            B[j, k] += c * (1 - t)
            B[j, k + 1] += c * t
    return B


class Model:
    def __init__(self, K, EP, EG, src, use):
        self.M = band_matrix(EG) @ K          # band flux per unit proton basis weight
        self.EP, self.src, self.use = EP, src, use
        self.EG, self.K = EG, K
        self.sys = SYSREL

    def shape(self, p, kind, w):
        E = self.EP
        if kind == "PL":
            return E ** -p[0]
        s1, ds, lEb = p
        x = E / 10**lEb
        return x**-s1 * (1 + x ** (ds / w)) ** -w

    def chi2(self, p, kind, w, return_A=False):
        g = self.M @ self.shape(p, kind, w)
        s = self.src
        F, u = s["F"], self.use
        # profile the normalisation: iterate twice because errors are asymmetric
        A = np.sum((g * F / s["hi_err"] ** 2)[u & ~s["ul"]]) / np.sum((g**2 / s["hi_err"] ** 2)[u & ~s["ul"]])
        for _ in range(3):
            m = A * g
            err = np.where(m > F, s["hi_err"], s["lo_err"])
            err = np.sqrt(err**2 + (self.sys * F) ** 2)
            meas = u & ~s["ul"]
            A = np.sum((g * F / err**2)[meas]) / np.sum((g**2 / err**2)[meas])
        m = A * g
        err = np.sqrt(np.where(m > F, s["hi_err"], s["lo_err"]) ** 2 + (self.sys * F) ** 2)
        c = np.where(s["ul"], np.where(m > F, ((m - F) / s["hi_err"]) ** 2, 0.0), ((m - F) / err) ** 2)
        c2 = float(np.sum(c[u]))
        return (c2, A) if return_A else c2

    def sed(self, p, kind, w, A):
        return A * (self.K @ self.shape(p, kind, w))


def in_bounds(p, kind):
    if kind == "PL":
        return 1.5 < p[0] < 3.5
    return all(BOUNDS[k][0] < v < BOUNDS[k][1] for k, v in zip(("s1", "ds", "lEb"), p))


def best_fit(mod, kind, w, fix_lEb=None):
    def obj(q):
        p = list(q) + ([fix_lEb] if fix_lEb is not None else [])
        return mod.chi2(p, kind, w) if in_bounds(p, kind) else 1e12
    if kind == "PL":
        starts = [[s] for s in np.arange(1.8, 3.2, 0.1)]
    elif fix_lEb is None:
        starts = [[s, d, l] for s in (1.8, 2.1, 2.4, 2.7) for d in (0.3, 0.8, 1.5) for l in (0.7, 1.3, 2.0, 2.7, 3.5)]
    else:
        starts = [[s, d] for s in (1.8, 2.1, 2.4, 2.7) for d in (0.1, 0.5, 1.0, 2.0)]
    starts = sorted(starts, key=obj)[:4]
    r = min((minimize(obj, s0, method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-4, maxiter=4000))
             for s0 in starts), key=lambda q: q.fun)
    p = list(r.x) + ([fix_lEb] if fix_lEb is not None else [])
    return p, float(r.fun)


def run_mcmc(mod, w, p0, nsteps=4000, seed=1):
    import emcee
    rng = np.random.default_rng(seed)

    def lnp(p):
        return -0.5 * mod.chi2(p, "SBPL", w) if in_bounds(p, "SBPL") else -np.inf
    nw = 32
    start = np.array(p0) + 1e-2 * rng.standard_normal((nw, 3))
    for k in range(nw):
        while not in_bounds(start[k], "SBPL"):
            start[k] = np.array(p0) + 1e-2 * rng.standard_normal(3)
    sm = emcee.EnsembleSampler(nw, 3, lnp)
    sm.run_mcmc(start, nsteps, progress=False)
    try:
        tau = float(np.max(sm.get_autocorr_time(tol=0)))
    except Exception:
        tau = float("nan")
    chain = sm.get_chain(discard=nsteps // 4, thin=10, flat=True)
    return chain, tau, float(np.mean(sm.acceptance_fraction))


def summarise(x):
    q = np.percentile(x, [2.5, 16, 50, 84, 97.5])
    return dict(p2_5=q[0], p16=q[1], median=q[2], p84=q[3], p97_5=q[4])


def main(fits_path, kernel_path, outdir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    kz = np.load(kernel_path)
    K, EP, EG = kz["K"], kz["EP"], kz["EG"]
    runs = [("SBPL w=0.1 all bands", 0.1, np.ones(8, bool)),
            ("SBPL w=0.5 all bands", 0.5, np.ones(8, bool)),
            ("SBPL w=0.1 E>300 MeV", 0.1, np.arange(8) >= 2)]
    summary, rows = {}, []
    fig, axes = plt.subplots(2, 3, figsize=(15, 9))
    for r_i, (label, fname) in enumerate(SOURCES.items()):
        src = read_fermi(fits_path, fname)
        res = dict(fermi=dict(name=fname, sqrt_ts=src["sqrt_ts"].round(2).tolist(), ul=src["ul"].tolist(),
                              LP=src["LP"], flags=src["flags"]), runs={})
        mod_all = Model(K, EP, EG, src, np.ones(8, bool))
        pPL, cPL = best_fit(mod_all, "PL", None)
        res["PL"] = dict(s=pPL[0], chi2=cPL, ndof=int(np.sum(mod_all.use)) - 2)
        chains = {}
        for rl, w, use in runs:
            mod = Model(K, EP, EG, src, use)
            p, c = best_fit(mod, "SBPL", w)
            chain, tau, acc = run_mcmc(mod, w, p)
            chains[rl] = chain
            pl_c = best_fit(mod, "PL", None)[1]
            d = dict(best=dict(s1=p[0], ds=p[1], s2=p[0] + p[1], Eb_GeV=10 ** p[2], chi2=c,
                               ndof=int(np.sum(use)) - 4, dchi2_vs_PL=pl_c - c),
                     post=dict(log10_Eb=summarise(chain[:, 2]), s1=summarise(chain[:, 0]),
                               ds=summarise(chain[:, 1]), s2=summarise(chain[:, 0] + chain[:, 1])),
                     mcmc=dict(autocorr_max=tau, acceptance=acc, n_samples=int(chain.shape[0])))
            res["runs"][rl] = d
            pb = d["post"]["log10_Eb"]
            rows.append([label, rl, f"{10**p[2]:.3g}", f"{10**pb['p16']:.3g}", f"{10**pb['median']:.3g}",
                         f"{10**pb['p84']:.3g}", f"{d['post']['s1']['median']:.2f}", f"{d['post']['s2']['median']:.2f}",
                         f"{d['post']['ds']['median']:.2f}", f"{c:.2f}/{d['best']['ndof']}", f"{d['best']['dchi2_vs_PL']:.1f}"])
        # profile chi2 over Eb (main run)
        lgrid = np.arange(0.4, 4.61, 0.05)
        prof = [best_fit(mod_all, "SBPL", 0.1, fix_lEb=l)[1] for l in lgrid]
        res["profile_w0.1"] = dict(log10_Eb=lgrid.tolist(), chi2=prof)
        summary[label] = res

        # --- plots: SED, profile, posterior (log Eb, ds)
        ax = axes[r_i, 0]
        Ec = np.sqrt(LO * HI)
        meas = ~src["ul"]
        rel_lo = np.sqrt((src["lo_err"] / src["F"]) ** 2 + SYSREL**2)
        rel_hi = np.sqrt((src["hi_err"] / src["F"]) ** 2 + SYSREL**2)
        y = src["nufnu"]
        ax.errorbar(Ec[meas], y[meas], yerr=[y[meas] * np.minimum(rel_lo[meas], 0.95), y[meas] * rel_hi[meas]],
                    xerr=[Ec[meas] - LO[meas], HI[meas] - Ec[meas]], fmt="o", color="k", label="FL16Y bands")
        if src["ul"].any():
            yul = (src["F"] + 2 * src["hi_err"]) / src["F"] * y
            ax.errorbar(Ec[src["ul"]], yul[src["ul"]], yerr=0.3 * yul[src["ul"]], uplims=True, fmt="v", color="k")
        p, c = best_fit(mod_all, "SBPL", 0.1)
        _, A = mod_all.chi2(p, "SBPL", 0.1, return_A=True)
        f = mod_all.sed(p, "SBPL", 0.1, A)
        # model curve: E^2 dN/dE (erg cm^-2 s^-1) from the kernel, normalised by the band-flux fit
        ax.plot(EG, f, color="C0", label=f"SBPL w=0.1, E_b={10**p[2]:.0f} GeV")
        _, A0 = mod_all.chi2(pPL, "PL", None, return_A=True)
        ax.plot(EG, mod_all.sed(pPL, "PL", None, A0), color="C3", ls=":", label=f"PL s={pPL[0]:.2f}")
        for ref in REFERENCE[label]:
            ax.axvline(ref["Eb"] / 10, color="0.6", ls="--", lw=0.8)
        ax.set(xscale="log", yscale="log", xlim=(0.04, 1500), ylim=(max(y[meas].min() * 0.05, 1e-13), y.max() * 4),
               xlabel="E_γ [GeV]", ylabel="E² dN/dE [erg cm⁻² s⁻¹]", title=f"{label} ({fname})")
        ax.legend(fontsize=8)
        ax = axes[r_i, 1]
        ax.plot(10**lgrid, np.array(prof) - min(prof), color="C0")
        for ref in REFERENCE[label]:
            ax.axvline(ref["Eb"], color="0.5", ls="--", lw=0.8)
            ax.text(ref["Eb"], 8.5, ref["ref"].split(" (")[0], rotation=90, fontsize=7, va="top")
        ax.axhline(1, color="0.7", lw=0.6)
        ax.axhline(4, color="0.7", lw=0.6)
        ax.set(xscale="log", ylim=(0, 10), xlabel="proton break E_b [GeV]", ylabel="Δχ² (profile)",
               title="Profile over E_b (w = 0.1, all bands)")
        ax = axes[r_i, 2]
        for rl, col in zip(chains, ("C0", "C1", "C2")):
            ch = chains[rl]
            ax.scatter(10 ** ch[::5, 2], ch[::5, 1], s=1, alpha=0.15, color=col, label=rl)
        for ref in REFERENCE[label]:
            ax.plot(ref["Eb"], ref["s2"] - ref["s1"], "k*", ms=10)
        ax.set(xscale="log", xlabel="proton break E_b [GeV]", ylabel="Δs = s2 − s1", ylim=(0, 3),
               title="Posterior samples (stars: published)")
        ax.legend(fontsize=7, markerscale=8)
    fig.tight_layout()
    fig.savefig(out / "validation_sed_profile_posterior.png", dpi=130)

    hdr = ["source", "run", "Eb_best", "Eb_p16", "Eb_med", "Eb_p84", "s1_med", "s2_med", "ds_med", "chi2/ndof", "dchi2_vs_PL"]
    with open(out / "fits.csv", "w") as fh:
        fh.write(",".join(hdr) + "\n")
        for r in rows:
            fh.write(",".join(r) + "\n")
    summary["reference"] = REFERENCE
    summary["settings"] = dict(sysrel=SYSREL.tolist(), bounds=BOUNDS, kernel=str(kernel_path),
                               note="E is total proton energy (naima); posteriors from emcee, 32 walkers x 4000 steps, burn 1/4")
    json.dump(summary, open(out / "summary.json", "w"), indent=1, default=float)
    print(",".join(hdr))
    for r in rows:
        print(",".join(r))
    for label in SOURCES:
        print(label, "PL:", summary[label]["PL"], "LP:", summary[label]["fermi"]["LP"])


if __name__ == "__main__":
    main(*sys.argv[1:4])
