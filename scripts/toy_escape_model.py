"""Toy model of CR escape and dilution around an SNR (illustrative, NOT a fit).

Ingredients (all stated so the reader can see what drives each feature):
- R(t): smooth piecewise power law, R ∝ t^m with m = 0.8 (ejecta-dominated) → 0.4 (Sedov) → 0.25
  (snowplough). t_Sed = 1 kyr, R(t_Sed) = 5 pc, t_sp = 30 kyr. V = m R / t.
- D at the shock: D_sh(E) = D0 (E/10 GeV)^δ, with D0 = 1e25 cm²/s and δ = 0.5.
- E_max(t) from the supervisor's draft: D_sh(E_max) = m² R² / (8 (1-m) t).
- Injection at the shock: dN/dE dt = Q(t) E^-s, s = 2.2, for E < E_max(t). Two normalisations:
    'pressure': Q ∝ ρ V² × (swept volume rate) ∝ R² V³   (constant CR-pressure efficiency; standard)
    'mass'    : Q ∝ R² V                                  (constant fraction of swept-up particles)
- Particles at E stay confined while E < E_max(t). When E_max falls below E (time t_esc(E)) they are
  released from the shell at R(t_esc) and diffuse with D_out(E):
    scenario A: D_out = D_sh (same suppressed D after escape)
    scenario B: D_out = 100 × D_sh
- Emission region = sphere of the CURRENT radius R(t), uniform gas. f_in(E,t) = fraction of escaped
  particles of energy E still inside R(t), from the exact 3D diffusion solution for a shell source.
- E_dil(t): the energy above E_max where f_in = 0.5. t_dil(E) is the same curve read the other way.
- Ignored: adiabatic losses, re-acceleration of escaped particles swept up again, gas geometry
  (shell vs uniform), pp losses, E_γ ≈ 0.1 E_p conversion.

Usage: python -I scripts/toy_escape_model.py <outdir>
"""
import sys
from pathlib import Path

import numpy as np

PC, YR = 3.0857e18, 3.156e7
S, DELTA, D0 = 2.2, 0.5, 1e25
T_SED, R_SED, T_SP = 1e3, 5.0, 3e4
B_FACTOR = 100.0

t = np.logspace(1, 5, 700)               # yr
E = np.logspace(0, 7, 500)               # GeV (protons)
lnt = np.log(t)


def sig(z):
    return 1 / (1 + np.exp(-z))


m = 0.8 - 0.4 * sig(np.log(t / T_SED) / 0.5) - 0.15 * sig(np.log(t / T_SP) / 0.5)
lnR = np.concatenate([[0], np.cumsum(0.5 * (m[1:] + m[:-1]) * np.diff(lnt))])
lnR += np.log(R_SED) - np.interp(np.log(T_SED), lnt, lnR)
R = np.exp(lnR)                          # pc
V = m * R * PC / (t * YR)                # cm/s

D_need = m**2 * (R * PC) ** 2 / (8 * (1 - m) * t * YR)
Emax = 10.0 * (D_need / D0) ** (1 / DELTA)
i_pk = int(np.argmax(Emax))


def D_sh(e):
    return D0 * (e / 10.0) ** DELTA


def f_inside(a_pc, Rnow_pc, D, tau_s):
    """Fraction of particles released from a shell of radius a (at time 0) that lie within Rnow after tau."""
    a, Rn = a_pc * PC, Rnow_pc * PC
    sig2 = 4 * D * tau_s
    if sig2 <= 0:
        return 1.0
    r = np.linspace(1e-6 * Rn, Rn, 400)
    w = np.sqrt(sig2)
    g = (np.exp(-((r - a) ** 2) / sig2) - np.exp(-((r + a) ** 2) / sig2)) / (np.sqrt(np.pi) * w)
    return float(np.clip(np.trapezoid(r / a * g, r), 0, 1))


def t_esc_of(e):
    """Time when E_max(t) drops below e on the decreasing branch (nan if never)."""
    if e >= Emax[i_pk]:
        return np.nan
    br = Emax[i_pk:]
    if e <= br[-1]:
        return np.nan
    return float(np.exp(np.interp(-np.log(e), -np.log(br), lnt[i_pk:])))


tesc = np.array([t_esc_of(e) for e in E])


def spectrum(t_obs, injection, scenario):
    """E² N(E) inside R(t_obs): confined + f_in × escaped. Also returns f_in and E_max(t_obs)."""
    j = np.searchsorted(t, t_obs)
    Q = R**2 * V**3 if injection == "pressure" else R**2 * V
    Q = Q / Q[np.searchsorted(t, T_SED)]
    dt = np.gradient(t)
    mask = E[None, :] < Emax[: j + 1, None]
    Nacc = (Q[: j + 1, None] * dt[: j + 1, None] * mask).sum(0) * E ** (-S)
    conf = E < Emax[j]
    fin = np.ones_like(E)
    for k, e in enumerate(E):
        if conf[k] or Nacc[k] == 0 or not np.isfinite(tesc[k]) or tesc[k] > t_obs:
            continue
        Dout = D_sh(e) * (1.0 if scenario == "A" else B_FACTOR)
        a = np.exp(np.interp(np.log(tesc[k]), lnt, lnR))
        fin[k] = f_inside(a, R[j], Dout, (t_obs - tesc[k]) * YR)
    N = np.where(conf, Nacc, fin * Nacc)
    return E**2 * N, fin, Emax[j]


def edil_curve(scenario):
    """E_dil(t): lowest E above E_max(t) with f_in < 0.5."""
    out = np.full_like(t, np.nan)
    Es = np.logspace(0, 7, 220)
    tes = np.array([t_esc_of(e) for e in Es])
    for j in range(i_pk + 1, len(t), 4):
        for e, te in zip(Es, tes):
            if e <= Emax[j] or not np.isfinite(te) or te > t[j]:
                continue
            Dout = D_sh(e) * (1.0 if scenario == "A" else B_FACTOR)
            a = np.exp(np.interp(np.log(te), lnt, lnR))
            if f_inside(a, R[j], Dout, (t[j] - te) * YR) < 0.5:
                out[j] = e
                break
    ok = np.isfinite(out)
    return t[ok], out[ok]


if __name__ == "__main__":
    outdir = Path(sys.argv[1])
    outdir.mkdir(parents=True, exist_ok=True)
    np.savez(outdir / "toy_escape_model_grid.npz", t=t, R=R, m=m, Emax=Emax)
    print(f"E_max peak {Emax[i_pk]:.3g} GeV at t = {t[i_pk]:.0f} yr")
    for tt in (300, 1e3, 3e3, 1e4, 3e4, 6e4):
        j = np.searchsorted(t, tt)
        print(f"t={tt:7.0f} yr  R={R[j]:5.1f} pc  m={m[j]:.2f}  E_max={Emax[j]:9.3g} GeV")
    for sc in ("A", "B"):
        tt, ed = edil_curve(sc)
        for q in (3e3, 1e4, 3e4, 6e4):
            k = np.searchsorted(tt, q)
            if k < len(tt):
                j = np.searchsorted(t, tt[k])
                print(f"scenario {sc}: t={tt[k]:7.0f}  E_dil={ed[k]:9.3g} GeV  E_dil/E_max={ed[k]/Emax[j]:8.1f}")
