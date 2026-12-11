"""IC 443 best case: where should the escape/dilution steepening show up, and what do the data say?

TOY MODEL FIT, NOT A MEASUREMENT OF D. All assumptions are listed here and in results/IC443_dilution/README.md.

Proton spectrum in the emitting gas:
    N(E) = A E^-s exp(-E/E_M) w(E)
    w(E) = 1                                 for E <= E_max (confined at the shock today)
    w(E) = fraction of escaped particles of energy E that are still in the emitting gas, otherwise
Escape history (Celli+2019 Eq. 9 form, verified in data/raw/celli2019):
    t_esc(E) = t_Sed (E/E_M)^(-1/beta),   E_M = 1 PeV at t_Sed = 1.6 kyr;
    beta is fixed by requiring t_esc(E_max) = t (today's E_max escapes now).
    Particles of energy E are released at t_esc from a shell of radius a = R (t_esc/t)^m and then diffuse with
    D_out(E) = D_out,0 (E/10 GeV)^delta for tau = t - t_esc.
    Scenario A: D_out,0 = D_sh,0 with D_sh(E_max) = m^2 R^2 / [8 (1-m) t]   (the supervisor's draft, same D after escape)
    Scenario B: D_out,0 free (grid), i.e. faster diffusion once particles leave the shock region.
Gas geometry ("where are the target protons"):
    uniform : uniform gas in the sphere r < R  -> w = f(r < R)
    thin    : dense layer of thickness l = 0.1 R centred on the shock -> w = f(R - l/2 < r < R + l/2)
    Confined particles (E <= E_max) are counted fully in both geometries.
f(r < X) for a shell source (radius a, diffusion width w^2 = 4 D tau) is the closed form
    f = 1/2 [erf((X-a)/w) + erf((X+a)/w)] - w/(2 a sqrt(pi)) [exp(-(X-a)^2/w^2) - exp(-(X+a)^2/w^2)]
Gamma rays: naima PionDecay (Kafexhiu+2014), computed once as a linear kernel on log-hat basis functions.
Ignored: pp and adiabatic losses, re-acceleration, time-dependent gas, the TeV/GeV region mismatch
(Fermi extended template vs TeV centroid), correlations between TeV pseudo-points.

Data:
    Fermi-LAT FL16Y (DS-008) band nuFnu for FL16Y J0617.2+2234e, bands 100 MeV - 1 TeV, + SysRel in quadrature.
    TeV: results/IC443_dilution/tev_inputs.csv (published power laws; status per row). Rows with use_as=points
    become 2 pseudo-points (at 1/4 and 3/4 of the log range) with butterfly errors + 20% cross-calibration.
    Rows with use_as=index (LHAASO-WCDA: normalisation ~6x above the IACTs) only constrain the mean model index.

Usage (naima env):  python -I scripts/model_IC443_dilution.py fermi/gll_psc_v41.fit \
                         results/IC443_dilution/tev_inputs.csv results/IC443_dilution
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import erf

PC, YR = 3.0857e18, 3.156e7
ERG_PER_GEV = 1.602e-3
# IC 443 inputs: DS-007 (the supervisor's table) t = 9487 yr, R = 7.7 pc, d = 1.18 kpc; m = 0.4 (Sedov) instead of the
# table m = 0.5, because m = 0.5 makes the supervisor's D_br formula give E_max constant in time (see T-001 summary).
T_NOW, R_NOW, M = 9487.0, 7.7, 0.4
T_SED, E_M = 1.6e3, 1.0e6           # Celli+2019 values (E_M in GeV)
L_THIN = 0.1
TEV_SYS = 0.20

EP = np.logspace(0, 7, 7 * 24 + 1)     # proton energies, GeV (basis nodes)
EG = np.logspace(-1.5, 5.5, 7 * 20 + 1)  # photon energies, GeV


# ----------------------------------------------------------------------------------------------- data
def read_fermi(path):
    from astropy.io import fits
    h = fits.open(path)
    d = h[1].data
    i = int(np.where(np.char.strip(d["Source_Name"]) == "FL16Y J0617.2+2234e")[0][0])
    lo = np.array([50, 100, 300, 1e3, 3e3, 1e4, 3e4, 1e5]) / 1e3            # GeV
    hi = np.array([100, 300, 1e3, 3e3, 1e4, 3e4, 1e5, 1e6]) / 1e3
    sysrel = np.array([0.1, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.1])
    flux, unc, nufnu, ts = d["Flux_Band"][i], d["Unc_Flux_Band"][i], d["nuFnu_Band"][i], d["Sqrt_TS_Band"][i]
    rel = np.where(np.isnan(unc[:, 0]), unc[:, 1], 0.5 * (np.abs(unc[:, 0]) + unc[:, 1])) / flux
    err = nufnu * np.sqrt(rel**2 + sysrel**2)
    use = ts > 2.0                                           # drops the 50-100 MeV band (sqrt TS = 0.9)
    return dict(E=np.sqrt(lo * hi), lo=lo, hi=hi, y=nufnu, err=err, use=use, sqrt_ts=ts,
                name=str(d["Source_Name"][i]).strip())


def read_tev(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    pts, idx = [], []
    for r in rows:
        N0, dN, g, dg = (float(r[k]) for k in ("N0_per_TeV_cm2_s", "N0_err", "index", "index_err"))
        E0, a, b = float(r["E0_TeV"]), float(r["Emin_TeV"]), float(r["Emax_TeV"])
        if r.get("use_as", "points") == "index":          # shape-only constraint: mean index over [a, b]
            idx.append(dict(inst=r["instrument"], Elo=a * 1e3, Ehi=b * 1e3, g=g, dg=dg))
            continue
        for q in (0.25, 0.75):
            E = a * (b / a) ** q                                  # TeV
            y = N0 * (E / E0) ** -g * E**2 * 1.602                # erg cm^-2 s^-1 (1 TeV = 1.602 erg)
            sl = np.sqrt((dN / N0) ** 2 + (dg * np.log(E / E0)) ** 2 + TEV_SYS**2)
            pts.append(dict(inst=r["instrument"], E=E * 1e3, y=y, err=y * sl))
    return rows, pts, idx


def index_chi2(lx, f, idx):
    """chi2 of the model's mean photon index over each index-only constraint (f = E^2 F on grid 10^lx)."""
    c = 0.0
    for q in idx:
        y1, y2 = (np.interp(np.log10(E), lx, np.log10(np.maximum(f, 1e-300))) for E in (q["Elo"], q["Ehi"]))
        gm = 2 - (y2 - y1) / np.log10(q["Ehi"] / q["Elo"])
        c += ((gm - q["g"]) / q["dg"]) ** 2
    return c


# --------------------------------------------------------------------------------------------- physics
def pion_kernel():
    """K[k, i]: E^2 dN/dE (erg cm^-2 s^-1 at 1 kpc, nH = 1) at EG[k] from a log-hat proton basis at EP[i]."""
    import astropy.units as u
    from naima.models import PionDecay
    x = np.log10(EP)
    dx = x[1] - x[0]
    K = np.zeros((EG.size, EP.size))
    for i, xi in enumerate(x):
        def pd(E, xi=xi):
            lx = np.log10(E.to_value(u.GeV))
            return np.clip(1 - np.abs(lx - xi) / dx, 0, None) / u.eV
        pdm = PionDecay(pd, nh=1 * u.cm**-3, Epmax=2e16 * u.eV, nEpd=200)
        K[:, i] = pdm.sed(EG * u.GeV, distance=1 * u.kpc).to_value(u.erg / u.cm**2 / u.s)
    return K


def frac_inside(X, a, w):
    w = np.maximum(w, 1e-30)
    return 0.5 * (erf((X - a) / w) + erf((X + a) / w)) - w / (2 * a * np.sqrt(np.pi)) * (
        np.exp(-((X - a) ** 2) / w**2) - np.exp(-((X + a) ** 2) / w**2))


def D_br():
    return M**2 * (R_NOW * PC) ** 2 / (8 * (1 - M) * T_NOW * YR)


def weight(E, Emax, delta, Dout0, geom):
    """Fraction of produced protons of energy E that sit in the emitting gas today."""
    beta = np.log(E_M / Emax) / np.log(T_NOW / T_SED)
    w = np.ones_like(E)
    esc = E > Emax
    tesc = T_SED * (E[esc] / E_M) ** (-1 / beta)
    a = R_NOW * PC * (np.minimum(tesc, T_NOW) / T_NOW) ** M
    wd = np.sqrt(4 * Dout0 * (E[esc] / 10) ** delta * (T_NOW - tesc) * YR)
    R = R_NOW * PC
    if geom == "uniform":
        f = frac_inside(R, a, wd)
    else:
        f = frac_inside(R * (1 + L_THIN / 2), a, wd) - frac_inside(R * (1 - L_THIN / 2), a, wd)
    w[esc] = np.clip(f, 0, 1)
    return w * np.exp(-E / E_M), beta


def dsh0(Emax, delta):
    return D_br() / (Emax / 10) ** delta


# ------------------------------------------------------------------------------------------------ fit
class Fitter:
    def __init__(self, K, fermi, tev, use_tev, idx=()):
        self.K = K
        self.idx = list(idx) if use_tev else []
        lx = np.log10(EG)
        E = list(fermi["E"][fermi["use"]])
        y = list(fermi["y"][fermi["use"]])
        e = list(fermi["err"][fermi["use"]])
        if use_tev:
            E += [p["E"] for p in tev]
            y += [p["y"] for p in tev]
            e += [p["err"] for p in tev]
        self.lxd, self.y, self.e = np.log10(E), np.array(y), np.array(e)
        self.lx = lx
        self.ndata = self.y.size + len(self.idx)

    def sed(self, s, Emax, delta, Dout0, geom):
        w, beta = weight(EP, Emax, delta, Dout0, geom)
        return self.K @ (EP**-s * w), beta

    def chi2_for(self, s, Emax, delta, Dout0, geom):
        f, _ = self.sed(s, Emax, delta, Dout0, geom)
        if not np.all(np.isfinite(f)) or f.max() <= 0:
            return 1e12, 0.0
        g = 10 ** np.interp(self.lxd, self.lx, np.log10(np.maximum(f, 1e-300)))
        A = np.sum(g * self.y / self.e**2) / np.sum(g**2 / self.e**2)       # analytic normalisation
        return float(np.sum(((A * g - self.y) / self.e) ** 2) + index_chi2(self.lx, f, self.idx)), A

    def fit(self, delta, Dout0, geom, fixed_Emax=None):
        """Dout0 = None -> scenario A (D_out = D_sh tied to E_max). Free: s, log10 E_max, norm.
        fixed_Emax: hold E_max (proton, GeV) fixed, e.g. The supervisor's reading E_max = table E_br = 239 GeV."""
        def obj(p):
            s, lE = p
            if fixed_Emax is not None:
                lE = np.log10(fixed_Emax)
            if not (1.6 < s < 3.2 and 0.5 < lE < 5.0):
                return 1e12
            D = dsh0(10**lE, delta) if Dout0 is None else Dout0
            return self.chi2_for(s, 10**lE, delta, D, geom)[0]
        grid = sorted((obj((s, lE)), s, lE) for s in np.arange(1.9, 2.81, 0.05) for lE in np.arange(0.6, 4.01, 0.1))
        rs = [minimize(obj, g[1:], method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-3, maxiter=400))
              for g in grid[:3]]
        r = min(rs, key=lambda q: q.fun)
        s, lE = r.x
        if fixed_Emax is not None:
            lE = np.log10(fixed_Emax)
        D = dsh0(10**lE, delta) if Dout0 is None else Dout0
        c2, A = self.chi2_for(s, 10**lE, delta, D, geom)
        return dict(s=s, Emax=10**lE, chi2=c2, A=A, Dout0=D, ndata=self.ndata)


def local_index(f):
    """Photon index Gamma = 2 - dln(E^2 F)/dlnE on the EG grid."""
    return 2 - np.gradient(np.log(np.maximum(f, 1e-300)), np.log(EG))


def e_dil_from_weight(Emax, delta, Dout0, geom, level=0.5):
    w, _ = weight(EP, Emax, delta, Dout0, geom)
    w = w / np.exp(-EP / E_M)
    j = np.where((EP > Emax) & (w < level))[0]
    return float(EP[j[0]]) if j.size else np.nan


def broken_pl_fit(fermi, tev, idx):
    """Phenomenological smoothly broken PL in photon space, Fermi >= 1 GeV + TeV, for a data-driven slope change."""
    m = fermi["use"] & (fermi["E"] > 1.0)
    E = np.r_[fermi["E"][m], [p["E"] for p in tev]]
    y = np.r_[fermi["y"][m], [p["y"] for p in tev]]
    e = np.r_[fermi["err"][m], [p["err"] for p in tev]]
    lxg = np.log10(EG)

    def model(p, E):
        lA, g1, g2, lEb = p
        return 10**lA * (E / 10**lEb) ** (2 - g1) * (1 + (E / 10**lEb) ** 2) ** (-(g2 - g1) / 2)

    def obj(p):
        return np.sum(((model(p, E) - y) / e) ** 2) + index_chi2(lxg, model(p, EG), idx)
    r = minimize(obj, [-10.3, 2.2, 3.0, 1.0], method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-4, fatol=1e-4))
    # 1-sigma on g2-g1 by profile scan
    best = r.fun
    dg = []
    for d in np.linspace(0.1, 1.6, 151):
        rr = minimize(lambda q: obj([q[0], q[1], q[1] + d, q[2]]), [r.x[0], r.x[1], r.x[3]], method="Nelder-Mead",
                      options=dict(maxiter=3000))
        dg.append((d, rr.fun - best))
    dg = np.array(dg)
    ok = dg[dg[:, 1] < 1.0, 0]
    return dict(lA=r.x[0], g1=r.x[1], g2=r.x[2], Eb=10 ** r.x[3], chi2=r.fun, n=E.size + len(idx),
                dgamma=r.x[2] - r.x[1], dgamma_lo=ok.min(), dgamma_hi=ok.max())


# ----------------------------------------------------------------------------------------------- main
def main(fermi_path, tev_path, outdir):
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    fermi = read_fermi(fermi_path)
    tev_rows, tev, idx = read_tev(tev_path)
    kp = out / "pion_kernel.npz"
    if kp.exists():
        K = np.load(kp)["K"]
    else:
        K = pion_kernel()
        np.savez_compressed(kp, K=K, EP=EP, EG=EG)
    fit_all = Fitter(K, fermi, tev, use_tev=True, idx=idx)
    fit_lat = Fitter(K, fermi, tev, use_tev=False)

    # 1) named cases at delta = 0.3, 0.5, 0.7
    cases = [("A_Emax239", None, 239.0), ("A", None, None), ("B26", 1e26, None), ("B265", 10**26.5, None),
             ("B27", 1e27, None), ("B28", 1e28, None)]
    recs, curves = [], {}
    for geom in ("uniform", "thin"):
        for delta in (0.3, 0.5, 0.7):
            for name, D, fixE in cases:
                for tag, F in (("Fermi+TeV", fit_all), ("Fermi only", fit_lat)):
                    r = F.fit(delta, D, geom, fixed_Emax=fixE)
                    f, beta = F.sed(r["s"], r["Emax"], delta, r["Dout0"], geom)
                    f = r["A"] * f
                    gi = local_index(f)
                    Edil = e_dil_from_weight(r["Emax"], delta, r["Dout0"], geom)
                    i1, i2 = np.searchsorted(EG, 1e3), np.searchsorted(EG, 25e3)
                    gam_wcda = 2 - np.log(f[i2] / f[i1]) / np.log(EG[i2] / EG[i1])
                    recs.append(dict(geometry=geom, delta=delta, scenario=name, data=tag, s=round(r["s"], 3),
                                     Ep_max_GeV=round(r["Emax"], 1), Eg_max_GeV=round(0.1 * r["Emax"], 2),
                                     log10_Dout0=round(np.log10(r["Dout0"]), 2), beta=round(beta, 2),
                                     Ep_dil_GeV=float(f"{Edil:.3g}"), Eg_dil_GeV=float(f"{0.1 * Edil:.3g}"),
                                     Gamma_1_25TeV=round(gam_wcda, 2), chi2=round(r["chi2"], 2), ndata=r["ndata"]))
                    if tag == "Fermi+TeV":
                        curves[f"{geom}|{delta}|{name}"] = dict(sed=f.tolist(), gamma=gi.tolist(), Edil=Edil,
                                                                Emax=r["Emax"], chi2=r["chi2"], s=r["s"])
    with open(out / "fits.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(recs[0]))
        w.writeheader()
        w.writerows(recs)

    # 2) chi2 map in (delta, log D_out0), Fermi+TeV, both geometries; scenario A as a profile per delta
    deltas = np.round(np.arange(0.2, 1.001, 0.05), 3)
    logDs = np.round(np.arange(24.5, 29.001, 0.125), 3)
    maps, scenA = {}, {}
    for geom in ("uniform", "thin"):
        C = np.full((deltas.size, logDs.size), np.nan)
        for i, dl in enumerate(deltas):
            for j, lD in enumerate(logDs):
                C[i, j] = fit_all.fit(dl, 10**lD, geom)["chi2"]
        maps[geom] = C
        scenA[geom] = [(float(dl), *(lambda r: (np.log10(r["Dout0"]), r["chi2"], r["Emax"]))(fit_all.fit(dl, None, geom)))
                       for dl in deltas]
    np.savez_compressed(out / "chi2_map.npz", deltas=deltas, logDs=logDs, uniform=maps["uniform"],
                        thin=maps["thin"], scenA_uniform=np.array(scenA["uniform"]),
                        scenA_thin=np.array(scenA["thin"]))

    bpl = broken_pl_fit(fermi, tev, idx)
    # D_out at the observed proton break along the best-fit valley of each geometry (what the data pin down)
    Ebr_p = 10 * bpl["Eb"]
    valley = {}
    for g in maps:
        rowsv = []
        for i, dl in enumerate(deltas):
            j = int(np.nanargmin(maps[g][i]))
            rowsv.append(dict(delta=float(dl), logD0=float(logDs[j]), chi2=float(maps[g][i, j]),
                              logD_at_Ebr=float(logDs[j] + dl * np.log10(Ebr_p / 10))))
        valley[g] = rowsv
    summary = dict(
        inputs=dict(t_yr=T_NOW, R_pc=R_NOW, m=M, t_Sed_yr=T_SED, E_M_GeV=E_M, l_thin_over_R=L_THIN, tev_sys=TEV_SYS,
                    D_br=D_br(), fermi_source=fermi["name"]),
        broken_pl=bpl,
        best_map={g: dict(chi2=float(np.nanmin(maps[g])),
                          delta=float(deltas[np.unravel_index(np.nanargmin(maps[g]), maps[g].shape)[0]]),
                          logD=float(logDs[np.unravel_index(np.nanargmin(maps[g]), maps[g].shape)[1]]))
                  for g in maps},
        valley=valley, Ebr_p_GeV=Ebr_p,
        ndata_joint=int(fit_all.ndata), ndata_lat=int(fit_lat.ndata))
    json.dump(summary, open(out / "summary.json", "w"), indent=1, default=float)
    json.dump(dict(EG=EG.tolist(), curves=curves,
                   fermi={k: (v.tolist() if hasattr(v, "tolist") else v) for k, v in fermi.items()},
                   tev=tev, tev_idx=idx, tev_rows=tev_rows), open(out / "curves.json", "w"), default=float)
    print(json.dumps(summary, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:4])
