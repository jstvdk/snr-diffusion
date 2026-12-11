"""T-001: energy above which escaped protons have left the emitting gas (E_dil), per SNR in DS-007.

FEASIBILITY ESTIMATE UNDER TOY ASSUMPTIONS, NOT A RESULT ABOUT D.

Definitions (see tasks/T-001_E_dil_per_remnant.md and results/E_dil/summary.md):
  D_out(E)   = D_out,0 (E/10 GeV)^δ                       (diffusion after escape)
  r_d(E, τ)  = sqrt(4 D_out(E) τ), with τ ≈ t (age)       (particles far above the break escaped long ago)
  E_dil      : r_d(E_dil, t) = R(t)  →  E_dil = 10 GeV [R² / (4 t D_out,0)]^(1/δ)
  E_max      : D_sh(E_max) = m² R² / [8 (1-m) t]           (the supervisor's draft Eq. d_emax2 = log D_br in DS-007)
  E_thin     : r_d = ℓ = 0.1 R (thin dense gas layer); between E_thin and E_dil the steepening is ~δ/2
  If E_dil (or E_thin) < E_max, it is set to E_max and flagged (dilution right at the break).
  All energies here are PROTON energies E_p unless the column says _gamma; E_γ ≈ 0.1 E_p.

E_max per source:
  - "table": E_max = E_br from DS-007, taken at face value as a proton energy (the supervisor's identification
    E_br = E_max). The column is heterogeneous (see results/E_dil/source_meta.csv).
  - "derived" (12 SNRs without E_br): E_max = 10 GeV (D_br / D_sh,0)^(1/δ), with D_sh,0 = 10^25.8 cm²/s,
    the DS-007 mean of log D_0 (computed there with δ = 0.3; reused for all δ: an assumption).

Cases:
  A  (D_out = D_sh): E_dil = E_max [2(1-m)/m²]^(1/δ); m = table value, and m = 0.25, 0.4, 0.5.
  B  (D_out,0 = 1e26, 1e27, 1e28 cm²/s at 10 GeV): E_dil from the formula above.
  δ = 0.3, 0.5, 0.7 for every case.
Ranges: min/max from (R_min, t_max) and (R_max, t_min) of DS-007; m is held fixed when t crosses 1e4 yr.
  Scenario A with a table E_br has no range (ratio depends on m only; E_br has no error in DS-007).

Coverage (γ-ray energies): Fermi-LAT 0.1–1000 GeV; TeV instruments 0.1–100 TeV.
  measurable    : E_γ,dil ≤ upper edge / 10^0.5   (≥ half a decade of coverage above E_dil)
  marginal      : upper / 10^0.5 < E_γ,dil ≤ upper
  not measurable: E_γ,dil > upper
  Three columns: Fermi only (upper 1 TeV), Fermi+TeV (upper 100 TeV), and "existing data"
  (Fermi+TeV only if a TeV spectrum of the SNR exists per source_meta.csv, else Fermi only).

Stretch (rough): power-law drop of E²F between E_γ,max and E_γ,dil, assuming photon index 2.7 there
  (a generic steep value, not per source): log10 drop = 0.7 log10(E_dil/E_max).

Optional check: E_dil from the exact shell-source fraction f_inside (scripts/toy_escape_model.py),
  50% threshold, with release at t_esc(E) from E_max(t) ∝ t^((2m-1)/δ) and source radius R(t_esc).

Usage: python -I scripts/compute_E_dil.py <DS-007 cleaned csv> <source_meta.csv> <outdir>
"""
import csv
import sys
from pathlib import Path

import numpy as np

PC, YR = 3.0857e18, 3.156e7
E0 = 10.0                      # GeV, reference energy of D
LOG_DSH0 = 25.8                # DS-007 mean log D_0 (cm²/s at 10 GeV), for derived E_max
DELTAS = (0.3, 0.5, 0.7)
M_ALT = (0.25, 0.4, 0.5)
DOUT0 = (1e26, 1e27, 1e28)
ELL = 0.1                      # thin-gas thickness ℓ / R
EG_FRAC = 0.1                  # E_γ ≈ 0.1 E_p
FERMI_HI, TEV_HI = 1e3, 1e5    # GeV (γ)
HALF_DEC = 10**0.5
GAMMA_ABOVE = 2.7              # assumed photon index between break and E_dil (stretch only)


def read_table(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.reader(f):
            if len(r) < 14 or not r[0].startswith("G"):
                continue
            try:
                vals = [float(x) for x in r[2:13]]
            except ValueError:
                continue                                  # LaTeX block rows
            tmin, tmax, t, dmin, dmax, d, size, Rmin, Rmax, R, m = vals
            ebr = float(r[13]) if r[13].strip() else np.nan
            rows.append(dict(SNR=r[0], Name=r[1], tmin=tmin, tmax=tmax, t=t, dmin=dmin, dmax=dmax, d=d,
                             Rmin=Rmin, Rmax=Rmax, R=R, m=m, E_br=ebr, logD_br_table=float(r[16])))
    return rows


def norm(s):
    return s.replace("−", "-").replace("G31.9", "G031.9").replace("G332.4", "G332.4")


def read_meta(path):
    with open(path, newline="", encoding="utf-8") as f:
        return {norm(r["SNR"]): r for r in csv.DictReader(f)}


def D_br(R_pc, t_yr, m):
    return m**2 * (R_pc * PC) ** 2 / (8 * (1 - m) * t_yr * YR)


def E_of_D(D, D0, delta):
    """Energy at which D0 (E/10 GeV)^δ = D."""
    return E0 * (D / D0) ** (1 / delta)


def classify(Eg, upper):
    if not np.isfinite(Eg):
        return "n/a"
    if Eg <= upper / HALF_DEC:
        return "measurable"
    if Eg <= upper:
        return "marginal"
    return "not measurable"


def case_values(src, scen, delta, m, dout0, R, t):
    """(E_max, E_dil_raw, E_thin_raw) in GeV (protons) at one (R, t)."""
    if np.isfinite(src["E_br"]):
        emax = src["E_br"]
    else:
        emax = E_of_D(D_br(R, t, m), 10**LOG_DSH0, delta)
    if scen == "A":
        edil = emax * (2 * (1 - m) / m**2) ** (1 / delta)
    else:
        edil = E_of_D((R * PC) ** 2 / (4 * t * YR), dout0, delta)
    ethin = edil * (ELL**2) ** (1 / delta)
    return emax, edil, ethin


def compute(rows, meta):
    out = []
    for s in rows:
        mt = meta.get(norm(s["SNR"]), {})
        tev = mt.get("tev_spectrum", "unknown")
        has_tev = tev in ("yes", "confused", "preliminary")
        cases = [("A", f"A_m_table", s["m"], None) ] + [("A", f"A_m{m:g}", m, None) for m in M_ALT] \
            + [("B", f"B_Dout{np.log10(d):.0f}", s["m"], d) for d in DOUT0]
        for scen, cname, m, dout0 in cases:
            for delta in DELTAS:
                corners = {"nom": (s["R"], s["t"]), "min": (s["Rmin"], s["tmax"]), "max": (s["Rmax"], s["tmin"])}
                vals = {k: case_values(s, scen, delta, m, dout0, *rt) for k, rt in corners.items()}
                rec = dict(SNR=s["SNR"], Name=s["Name"], case=f"{cname}_d{delta:g}", scenario=scen,
                           m_used=m, m_table=s["m"], delta=delta,
                           D_out0=("=D_sh" if scen == "A" else f"{dout0:.0e}"),
                           t_yr=s["t"], t_min=s["tmin"], t_max=s["tmax"], d_kpc=s["d"],
                           R_pc=s["R"], R_min=s["Rmin"], R_max=s["Rmax"],
                           logD_br_m=np.log10(D_br(s["R"], s["t"], m)), logD_br_table=s["logD_br_table"],
                           E_br_table=s["E_br"], E_max_source=("table" if np.isfinite(s["E_br"]) else "derived"),
                           E_br_type=mt.get("E_br_type", ""))
                emax = vals["nom"][0]
                rec["Ep_max"] = emax
                rec["Ep_max_min"] = min(vals["min"][0], vals["max"][0])
                rec["Ep_max_max"] = max(vals["min"][0], vals["max"][0])
                for tag, idx in (("dil", 1), ("thin", 2)):
                    for k in ("nom", "min", "max"):
                        em, raw = vals[k][0], vals[k][idx]
                        v = max(raw, em)
                        key = f"Ep_{tag}" if k == "nom" else f"Ep_{tag}_{k}"
                        rec[key] = v
                        if k == "nom":
                            rec[f"{tag}_at_break_flag"] = raw < em
                    lo, hi = sorted((rec[f"Ep_{tag}_min"], rec[f"Ep_{tag}_max"]))
                    rec[f"Ep_{tag}_min"], rec[f"Ep_{tag}_max"] = lo, hi
                rec["Edil_over_Emax"] = rec["Ep_dil"] / emax
                for k in ("", "_min", "_max"):
                    rec[f"Eg_dil{k}"] = EG_FRAC * rec[f"Ep_dil{k}"]
                rec["Eg_thin"] = EG_FRAC * rec["Ep_thin"]
                rec["Eg_max"] = EG_FRAC * emax
                rec["class_fermi"] = classify(rec["Eg_dil"], FERMI_HI)
                rec["class_fermi_tev"] = classify(rec["Eg_dil"], TEV_HI)
                rec["class_fermi_tev_range"] = (classify(rec["Eg_dil_min"], TEV_HI) + " / "
                                                + classify(rec["Eg_dil_max"], TEV_HI))
                rec["class_existing_data"] = classify(rec["Eg_dil"], TEV_HI if has_tev else FERMI_HI)
                rec["class_thin_fermi_tev"] = classify(rec["Eg_thin"], TEV_HI)
                rec["log10_E2F_drop_rough"] = (GAMMA_ABOVE - 2) * np.log10(rec["Edil_over_Emax"])
                rec["tev_spectrum"] = tev
                rec["tev_status"] = mt.get("tev_status", "unverified")
                rec["tev_ref"] = mt.get("tev_ref", "")
                rec["psr_pwn_confusion"] = mt.get("psr_pwn_confusion", "")
                out.append(rec)
    return out


# ------------------------------------------------------------------ optional check with f_inside
def f_inside(a_pc, Rnow_pc, D, tau_s):
    """Same as scripts/toy_escape_model.f_inside (copied to avoid running that module's grid)."""
    a, Rn = a_pc * PC, Rnow_pc * PC
    sig2 = 4 * D * tau_s
    if sig2 <= 0:
        return 1.0
    r = np.linspace(1e-6 * Rn, Rn, 400)
    w = np.sqrt(sig2)
    g = (np.exp(-((r - a) ** 2) / sig2) - np.exp(-((r + a) ** 2) / sig2)) / (np.sqrt(np.pi) * w)
    return float(np.clip(np.trapezoid(r / a * g, r), 0, 1))


def edil_exact(R, t, m, emax, delta, dout0_fn):
    """Lowest E > E_max with f_inside < 0.5; release at t_esc(E) = t (E/E_max)^(δ/(2m-1)) from R(t_esc)."""
    for E in np.logspace(np.log10(emax) + 0.01, np.log10(emax) + 12, 1200):
        tesc = t * (E / emax) ** (delta / (2 * m - 1))
        a = R * (tesc / t) ** m
        if f_inside(a, R, dout0_fn(E), (t - tesc) * YR) < 0.5:
            return E, tesc
    return np.nan, np.nan


def exact_check(rows, delta=0.5):
    picks = {"W28": None, "W51C": None, "IC 443": 0.4}      # IC 443: m=0.5 gives E_max constant in t
    lines = []
    for s in rows:
        if s["Name"] not in picks:
            continue
        m = picks[s["Name"]] or s["m"]
        R, t = s["R"], s["t"]
        emax = s["E_br"]
        dsh0 = D_br(R, t, m) / (emax / E0) ** delta         # D_sh,0 consistent with E_max = E_br
        for scen, fn in (("A", lambda E: dsh0 * (E / E0) ** delta),
                         ("B_Dout27", lambda E: 1e27 * (E / E0) ** delta)):
            Ea = (emax * (2 * (1 - m) / m**2) ** (1 / delta) if scen == "A"
                  else E_of_D((R * PC) ** 2 / (4 * t * YR), 1e27, delta))
            Ea = max(Ea, emax)
            Ex, tesc = edil_exact(R, t, m, emax, delta, fn)
            lines.append(dict(Name=s["Name"], m=m, delta=delta, scenario=scen, Ep_max=emax,
                              Ep_dil_analytic=Ea, Ep_dil_exact=Ex, t_esc_yr=tesc,
                              ratio_exact_over_analytic=Ex / Ea))
    return lines


def write_csv(path, recs):
    keys = list(recs[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for r in recs:
            w.writerow({k: (f"{v:.4g}" if isinstance(v, float) else v) for k, v in r.items()})


if __name__ == "__main__":
    table, metap, outdir = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    outdir.mkdir(parents=True, exist_ok=True)
    rows = read_table(table)
    meta = read_meta(metap)
    assert len(rows) == 23, len(rows)
    missing = [r["SNR"] for r in rows if norm(r["SNR"]) not in meta]
    assert not missing, missing
    dev = max(abs(np.log10(D_br(r["R"], r["t"], r["m"])) - r["logD_br_table"]) for r in rows)
    print(f"read {len(rows)} SNRs; max |log D_br recomputed - table| = {dev:.3f} dex")
    recs = compute(rows, meta)
    write_csv(outdir / "E_dil_table.csv", recs)
    chk = exact_check(rows)
    write_csv(outdir / "f_inside_check.csv", chk)
    for c in chk:
        print({k: (f"{v:.3g}" if isinstance(v, float) else v) for k, v in c.items()})
    print(f"wrote {len(recs)} rows to {outdir / 'E_dil_table.csv'}")
