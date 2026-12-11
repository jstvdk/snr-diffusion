"""Screening run (D-017 step 1): Fermi-only proton-break fits for a candidate SNR sample, plus status classes.

Sample = Suzuki+2022 (38) U DS-007 / the supervisor (23) U census remnants that are clean (D-014) and curved
(best_LP_SigCurv > 5) U remnants listed in the hadronic-evidence table (results/screening/hadronic_evidence.csv).
Each remnant uses the census "best" FL16Y source (results/census/green_fermi_census.csv).

Model and likelihood: identical to scripts/fit_catalogue_tev.py with no TeV terms (D-018/D-019):
pi0 decay from a smoothly broken power law in total proton energy (w = 0.1), free A, 8 FL16Y bands.
Leptonic sources are fitted with the same model: the proton-space numbers are then only a shape description.

Status classes (PROPOSED, D-020):
    faint           fewer than 4 bands with sqrt(TS) > 2
    no break        dchi2(break vs no break) < 4
    measured        dchi2 >= 4, 95% interval of E_p,br narrower than 1.3 dex, and its upper end < 1000 GeV
    needs TeV       dchi2 >= 4 but the break is not localised by Fermi alone (otherwise)
    not converged   flagged in addition when tau_max > nsteps / 50 (emcee guidance)

Usage (naima env):
    python -I scripts/screen_breaks.py fermi/gll_psc_v41.fit results/IC443_dilution/pion_kernel.npz results/screening
"""
import csv
import json
import re
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fit_catalogue_tev import Joint, best, mcmc  # noqa: E402
from validate_catalogue_sed import read_fermi, summarise  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
NSTEPS = 15000


def key(s):
    m = re.match(r"G0*([0-9.]+)([+-])0*([0-9.]+)", s.strip().replace("\u2212", "-"))
    return (round(float(m.group(1)), 1), round(float(m.group(2) + m.group(3)), 1))


def build_sample():
    census = list(csv.DictReader(open(ROOT / "results/census/green_fermi_census.csv")))
    by_key = {key(r["green_name"]): r for r in census}
    why = {}
    for r in csv.DictReader(open(ROOT / "literature/suzuki2022_sample.csv")):
        why.setdefault(key(r["green_name"]), set()).add("Suzuki22")
    rows = list(csv.reader(open(ROOT / "supervisor_documents/SNR_diffusion_and_escape_Cleaned_table.csv")))
    for r in rows:
        if r and r[0].startswith("G"):
            why.setdefault(key(r[0]), set()).add("DS-007")
    for r in census:
        try:
            curv = float(r["best_LP_SigCurv"])
        except ValueError:
            continue
        if r["category"] in ("A_snr_class", "B_spp", "C_positional") and r["clean"] == "True" and curv > 5:
            why.setdefault(key(r["green_name"]), set()).add("census clean+curved")
    ev = ROOT / "results/screening/hadronic_evidence.csv"
    if ev.exists():
        for r in csv.DictReader(open(ev)):
            why.setdefault(key(r["green_name"]), set()).add("evidence table")
    out = []
    for k, w in sorted(why.items()):
        c = by_key.get(k)
        out.append(dict(key=k, green_name=c["green_name"] if c else f"G{k[0]}{k[1]:+.1f}",
                        other_names=c["other_names"] if c else "", why=";".join(sorted(w)),
                        fermi=c["best_fermi"] if c else "", category=c["category"] if c else "not in census",
                        clean=c["clean"] if c else "", psr_pwn=c["psr_pwn_names"] if c else "",
                        n_shared=c["best_n_snr_shared"] if c else "", extended=c["best_extended"] if c else "",
                        flags=c["best_Flags"] if c else "", age_kyr="", dist_kpc=""))
    return out


def fit_one(args):
    s, fits_path, kernel_path = args
    if not s["fermi"]:
        return dict(s, status="no Fermi source")
    kz = np.load(kernel_path)
    src = read_fermi(fits_path, s["fermi"])
    nsig = int(np.sum(src["sqrt_ts"] > 2))
    J = Joint(kz["K"], kz["EP"], kz["EG"], src, [], [])
    q, c = best(J)
    ch, tau, acc = mcmc(J, q, nsteps=NSTEPS)
    c_nb = min(J.chi2([s1, 0.0, 1.0, J.A_guess([s1, 0.0, 1.0]) + dl])
               for s1 in np.arange(1.6, 3.4, 0.01) for dl in np.arange(-0.3, 0.31, 0.02))
    P = {k: summarise(v) for k, v in dict(lEb=ch[:, 2], s1=ch[:, 0], ds=ch[:, 1]).items()}
    d = c_nb - c
    lo, hi = 10 ** P["lEb"]["p2_5"], 10 ** P["lEb"]["p97_5"]
    if nsig < 4:
        status = "faint"
    elif d < 4:
        status = "no break"
    elif np.log10(hi / lo) < 1.3 and hi < 1000:
        status = "measured"
    else:
        status = "needs TeV"
    # save a thinned chain for plotting
    np.save(Path(OUT) / "chains" / (s["green_name"] + ".npy"), ch[::5].astype(np.float32))
    sed_q = q
    from validate_catalogue_sed import LO, HI  # noqa
    return dict(s, status=status, converged=bool(tau < NSTEPS / 50), tau=round(tau), n_sig_bands=nsig,
                dchi2_break=round(d, 2), chi2=round(c, 2), ndof=4,
                Eb_best=10 ** q[2], Eb_p16=10 ** P["lEb"]["p16"], Eb_med=10 ** P["lEb"]["median"],
                Eb_p84=10 ** P["lEb"]["p84"], Eb_p2_5=lo, Eb_p97_5=hi,
                s1_med=P["s1"]["median"], ds_med=P["ds"]["median"], ds_p16=P["ds"]["p16"], ds_p84=P["ds"]["p84"],
                ds_p2_5=P["ds"]["p2_5"], ds_p97_5=P["ds"]["p97_5"],
                best_q=[float(x) for x in sed_q],
                bands=dict(F=src["F"].tolist(), lo=src["lo_err"].tolist(), hi=src["hi_err"].tolist(),
                           ul=src["ul"].tolist(), nufnu=src["nufnu"].tolist(), sqrt_ts=src["sqrt_ts"].tolist()))


OUT = None


def main(fits_path, kernel_path, outdir):
    global OUT
    OUT = outdir
    out = Path(outdir)
    (out / "chains").mkdir(parents=True, exist_ok=True)
    sample = build_sample()
    print(len(sample), "remnants in sample")
    with Pool(6, initializer=_init, initargs=(outdir,)) as pool:
        res = pool.map(fit_one, [(s, fits_path, kernel_path) for s in sample])
    # model SEDs for the page
    kz = np.load(kernel_path)
    K, EP, EG = kz["K"], kz["EP"], kz["EG"]
    for r in res:
        if "best_q" in r:
            q = r["best_q"]
            x = EP / 10 ** q[2]
            r["model_sed"] = (10 ** q[3] * (K @ (x ** -q[0] * (1 + x ** (q[1] / 0.1)) ** -0.1))).tolist()
    json.dump(dict(EG=EG.tolist(), results=res), open(out / "screening.json", "w"), default=float)
    cols = ["green_name", "other_names", "why", "fermi", "category", "clean", "psr_pwn", "n_shared", "extended",
            "status", "converged", "tau", "n_sig_bands", "dchi2_break", "chi2", "Eb_best", "Eb_p2_5", "Eb_p16",
            "Eb_med", "Eb_p84", "Eb_p97_5", "s1_med", "ds_med", "ds_p2_5", "ds_p97_5"]
    with open(out / "screening.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, cols, extrasaction="ignore")
        w.writeheader()
        for r in res:
            w.writerow({k: (f"{v:.4g}" if isinstance(v, float) else v) for k, v in r.items()})
    from collections import Counter
    print(Counter(r["status"] for r in res))


def _init(outdir):
    global OUT
    OUT = outdir


if __name__ == "__main__":
    main(*sys.argv[1:4])
