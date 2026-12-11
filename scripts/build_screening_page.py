"""Build results/screening/page/data.json for the screening page (index.html in the same folder).

Joins: screening.json (Fermi-only fits), results/tiers/hadronic_tiers.csv (tiers, PROPOSED D-025; hadronic_evidence.csv only for names), catalogue_tev_fits/summary.json
(Fermi+TeV fits for IC 443, W 51C, W 28) and ages:
  primary   Suzuki+2022 Table 2 "best age" t_b (read from literature/Suzuki_etal_2022.pdf; '= tp' / '= tdyn' resolved)
  fallback  DS-007 (the supervisor's table, Manitoba ranges), geometric mean of min and max
"Check first" reasons are computed here (rules in CHECK_RULES below).

Usage: python3 -I scripts/build_screening_page.py
"""
import csv
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results/screening/page"

# Suzuki+2022 Table 2: t_b in kyr (central, lo, hi); None where not given
SUZUKI_AGE = {
    "G111.7-2.1": (0.34, None, None), "G109.1-1.0": (18, 3.5, 35), "G348.7+0.3": (1.1, 0.63, 2.5),
    "G74.0-8.5": (13, None, None), "G349.7+0.2": (1.3, 1.1, 1.7), "G78.2+2.1": (3.2, None, None),
    "G33.6+0.1": (2, 1.9, 2), "G291.0-0.1": (3, 2.6, 3.4), "G326.3-1.8": (30, 26, 34),
    "G260.4-3.4": (4.58, 4.01, 5.15), "G332.4-0.4": (3.4, None, None), "G315.4-2.3": (1.835, None, None),
    "G347.3-0.5": (1.8, 1.6, 2.1), "G327.6+14.6": (1.014, None, None), "G120.1+1.4": (0.448, None, None),
    "G49.2-0.7": (30, None, None), "G31.9+0.0": (45, 38, 49), "G348.5+0.1": (52, 48, 64),
    "G166.0+4.3": (69, 65, 75), "G359.1-0.5": (19, 17, 21), "G89.0+4.7": (170, 110, 250),
    "G160.9+2.6": (20, 19, 22), "G189.1+3.0": (12, 11, 13), "G304.6+0.1": (57, 46, 78),
    "G6.4-0.1": (35, 32, 41), "G34.7-0.4": (18.6, 14.9, 22.4), "G43.3-0.2": (5.2, 4.7, 5.7),
    "G24.7+0.6": (9.5, None, None), "G73.9+0.9": (12, 11, 12), "G132.7+1.3": (30, 27, 33),
    "G205.5+0.5": (30, None, None), "G266.2-1.2": (3.9, None, None), "G180.0-1.7": (114, 80.9, 147),
    "G8.7-0.1": (32, 27, 36), "G23.3-0.3": (59.8, 49.1, 70.4),
}


def key(s):
    m = re.match(r"G0*([0-9.]+)([+-])0*([0-9.]+)", s.strip().replace("−", "-"))
    return (round(float(m.group(1)), 1), round(float(m.group(2) + m.group(3)), 1))


def supervisor_ages():
    out = {}
    rows = list(csv.reader(open(ROOT / "supervisor_documents/SNR_diffusion_and_escape_Cleaned_table.csv")))
    for r in rows:
        if r and r[0].startswith("G"):
            try:
                a, b = float(r[2]), float(r[3])
                out[key(r[0])] = (float(f"{math.sqrt(a * b) / 1e3:.2g}"), a / 1e3, b / 1e3)
            except ValueError:
                pass
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    scr = json.load(open(ROOT / "results/screening/screening.json"))
    ev = {key(r["green_name"]): r for r in csv.DictReader(open(ROOT / "results/screening/hadronic_evidence.csv"))}
    # D-025: tiers and evidence from published compilations (scripts/hadronic_tiers.py) replace the memory table
    tiers = {key(r["green_name"]): r for r in csv.DictReader(open(ROOT / "results/tiers/hadronic_tiers.csv"))}
    sa = {key(k): v for k, v in SUZUKI_AGE.items()}
    ja = supervisor_ages()
    tev = json.load(open(ROOT / "results/catalogue_tev_fits/summary.json"))
    tev_map = {"G189.1+3.0": "IC 443", "G49.2-0.7": "W 51C", "G6.4-0.1": "W 28", "G43.3-0.2": "W 49B",
               "G349.7+0.2": "G349.7+0.2", "G348.5+0.1": "CTB 37A", "G359.1-0.5": "G359.1-0.5", "G23.3-0.3": "W 41"}
    shared = {}
    for r in scr["results"]:
        if r.get("fermi"):
            shared.setdefault(r["fermi"], []).append(r["green_name"])
    rows = []
    for r in scr["results"]:
        k = key(r["green_name"])
        e = ev.get(k, {})
        t = tiers.get(k, {})
        tier = t.get("tier", "U")
        if k in sa:
            age = dict(t=sa[k][0], lo=sa[k][1], hi=sa[k][2], src="Suzuki+2022 t_b")
        elif k in ja:
            age = dict(t=ja[k][0], lo=ja[k][1], hi=ja[k][2], src="DS-007 (Manitoba), geometric mean")
        else:
            age = None
        # page shows the action class (D-026) as the tier code; the detailed tier is kept as tier_detail
        code = {"hadronic": "H", "uncertain": "U", "excluded": "X"}[t.get("cls", "excluded")]
        d = dict(green=r["green_name"], name=e.get("name") or r.get("other_names") or "", tier=code,
                 tier_detail=tier, cls_reason=t.get("cls_reason", ""),
                 status=r["status"], why=r["why"], fermi=r.get("fermi", ""), age=age,
                 evidence=dict(maser="yes" if t.get("maser") == "1" else "no",
                               mc=f"{t.get('strength', '?')} (line broadening {'yes' if t.get('line_broadening') == '1' else 'no'}, "
                                  f"shock tracer {'yes' if t.get('shock_tracer') == '1' else 'no'}, "
                                  f"morphological match {'yes' if t.get('morph_agreement') == '1' else 'no'}; Jiang group {t.get('jiang_group') or '-'})",
                               pion=t.get("pion_bump") or (("hadronic model preferred: " + t["hadronic_model_preferred"]) if t.get("hadronic_model_preferred") else ""),
                               confusion=t.get("confusion", ""),
                               source=t.get("evidence_sources", ""),
                               verify="no",
                               note="; ".join(x for x in (t.get("flags", ""), "Zhou survey: " + t.get("zhou_survey_note", ""),
                                                           f"earlier memory-based tier: {t.get('old_tier', '')}") if x)),
                 shared_with=[g for g in shared.get(r.get("fermi"), []) if g != r["green_name"]],
                 psr_pwn=r.get("psr_pwn", ""), census_shared=r.get("n_shared", ""))
        for f in ("converged", "tau", "n_sig_bands", "dchi2_break", "chi2", "Eb_p2_5", "Eb_p16", "Eb_med", "Eb_p84",
                  "Eb_p97_5", "s1_med", "ds_med", "ds_p16", "ds_p84", "ds_p2_5", "ds_p97_5", "bands", "model_sed"):
            if f in r:
                d[f] = r[f]
        if r["green_name"] in tev_map:
            run = tev[tev_map[r["green_name"]]]["runs"]["Fermi+TeV"]
            P = run["post"]
            d["tev"] = dict(Eb_p2_5=10 ** P["log10_Eb"]["p2_5"], Eb_p16=10 ** P["log10_Eb"]["p16"],
                            Eb_med=10 ** P["log10_Eb"]["median"], Eb_p84=10 ** P["log10_Eb"]["p84"],
                            Eb_p97_5=10 ** P["log10_Eb"]["p97_5"], ds_med=P["ds"]["median"],
                            ds_p16=P["ds"]["p16"], ds_p84=P["ds"]["p84"],
                            dchi2_break=run["best"]["dchi2_vs_nobreak"],
                            chi2=run["best"]["chi2"], ndof=run["best"]["ndof"],
                            consistent=run["best"]["chi2"] / max(run["best"]["ndof"], 1) < 3,
                            measured=run["best"]["dchi2_vs_nobreak"] >= 4 and
                            P["log10_Eb"]["p97_5"] - P["log10_Eb"]["p2_5"] < 1.3 and
                            10 ** P["log10_Eb"]["p97_5"] < 1000 and
                            run["best"]["chi2"] / max(run["best"]["ndof"], 1) < 3)

        # check-first reasons (CHECK_RULES)
        why = []
        if tier in ("H1", "H2") and r["status"] == "no break":
            why.append("Hadronic tier but no GeV break: hardening, break below ~5 GeV, or a blend?")
        if d["shared_with"]:
            why.append("Shares its Fermi source with " + ", ".join(d["shared_with"]) + ": association ambiguous")
        if tier in ("L", "C", "Y") and r["status"] == "measured":
            why.append("Break measured in a confused or leptonic-favoured source: the break may not be hadronic")
        if r["status"] == "faint" and r.get("dchi2_break", 0) >= 9:
            why.append("Faint (< 4 significant bands) yet a strong break preference: worth a dedicated analysis")
        if r["status"] == "no Fermi source":
            why.append("No Fermi counterpart in our census, although interacting: check the cross-match")
        if tier == "N" and r["status"] in ("measured", "needs TeV"):
            why.append("Break-like spectrum, but no cloud-contact evidence in the compilations (Zhou survey text not parsed yet)")
        if r["status"] in ("measured", "needs TeV") and not r.get("converged", True):
            why.append("MCMC not converged (tau > N/50)")
        if d.get("tev") and not d["tev"]["consistent"]:
            why.append(f"TeV spectrum inconsistent with the GeV break model (chi2 {d['tev']['chi2']:.0f}/{d['tev']['ndof']}): second component or confusion")
        d["check"] = why
        d["verify_evidence"] = False
        rows.append(d)
    # injection-recovery classes (D-021): contiguous E_b runs with P_det >= thr, length >= 0.5 dex
    inj_path = ROOT / "results/screening/injection_recovery.json"
    inj = json.load(open(inj_path)) if inj_path.exists() else None
    def run(grid, p, thr):
        best, cur = None, []
        for Eb, v in zip(grid, p):
            if v >= thr:
                cur.append(Eb)
                if best is None or math.log10(cur[-1] / cur[0]) > math.log10(best[1] / best[0]):
                    best = (cur[0], cur[-1])
            else:
                cur = []
        return best if best and math.log10(best[1] / best[0]) >= 0.5 - 1e-9 else None
    if inj:
        by = {x["green"]: x for x in inj["results"]}
        for d in rows:
            x = by.get(d["green"])
            if not x:
                continue
            g = x["Eb_grid"]
            ic, w4 = run(g, x["pdet"]["IC443-like"], 0.9), run(g, x["pdet"]["W44-like"], 0.9)
            if (d.get("dchi2_break") or 0) >= 4:
                cls = "break hinted"
            elif ic:
                cls = "break excluded"
            elif w4:
                cls = "strong break excluded"
            elif run(g, x["pdet"]["W44-like"], 0.68):
                cls = "weakly limited"
            else:
                cls = "undetectable"
            d["inj"] = dict(pdet=x["pdet"], grid=g, s_obs=x["s_obs"], cls=cls, ic90=ic, w44_90=w4)
            if cls == "undetectable" and d["tier_detail"] in ("H1", "H2", "H3"):
                d["check"].append("No break seen, but none could have been detected: needs a dedicated analysis or TeV")
            if cls == "break excluded" and d["tier_detail"] in ("H1", "H2"):
                d["check"].append(f"No break in {ic[0]:g}-{ic[1]:g} GeV although one would have been seen: genuinely different from W 44 / IC 443")
    data = dict(EG=scr["EG"], rows=rows, inj_meta=dict(n_real=inj["n_real"], templates=inj["templates"]) if inj else None,
                suzuki_trend=dict(A_GeV=270, lo=140, hi=510, slope=-0.77, slope_err=0.23,
                                  note="Suzuki+2022: E_gamma,br = 270 (140-510) GeV (t_b/1 kyr)^(-0.77 +- 0.23)"),
                bands=dict(lo=[0.05, 0.1, 0.3, 1, 3, 10, 30, 100], hi=[0.1, 0.3, 1, 3, 10, 30, 100, 1000]))
    def clean(o):  # NaN/inf are not valid JSON (catalogue UL bands have NaN lower errors)
        if isinstance(o, float):
            return o if math.isfinite(o) else None
        if isinstance(o, dict):
            return {k: clean(v) for k, v in o.items()}
        if isinstance(o, list):
            return [clean(v) for v in o]
        return o
    json.dump(clean(data), open(OUT / "data.json", "w"), separators=(",", ":"), allow_nan=False)
    print(len(rows), "rows;", sum(1 for d in rows if d["check"]), "with check reasons")
    from collections import Counter
    print(Counter(d["inj"]["cls"] for d in rows if "inj" in d))
    for d in rows:
        if "inj" in d:
            print(f'{d["green"]:12s} {d["name"][:12]:12s} {d["tier"]:2s} {d["inj"]["cls"]:22s} IC443-90 {d["inj"]["ic90"]} W44-90 {d["inj"]["w44_90"]}')


if __name__ == "__main__":
    main()
