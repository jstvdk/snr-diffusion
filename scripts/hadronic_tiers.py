"""C (D-025): rule-based hadronic tiers from published compilations, replacing the memory-based evidence table.

Inputs (all read-only):
  Jiang et al. 2010 Table 2 (text extracted from DS-023 Jiang_2010.pdf by pdftotext -layout; path given on the command
      line): SNR-MC contact compilation, all sky, with evidence keywords and group Y / Y? / ?
  Zhou et al. 2023 Table 3 (DS-025 VizieR J/ApJS/268/61/table3): SNR-MC evidence from previous works,
      MWISP coverage 1 < l < 230 deg, |b| < 5.5 deg (OH 1720 MHz maser, broad CO lines, CO spatial correlation, other)
  census (results/census/green_fermi_census.csv): Green type (C = composite), PSR/MSP/PWN overlaps
  ages: results/screening/page/data.json (Suzuki+2022 t_b, else DS-007)
  pion evidence: PION below, each entry checked in a local paper on 2026-12-11

Evidence flags per SNR:
  maser   : OH 1720 MHz maser (Jiang 'OH maser' or Zhou T3 OH column)
  lb      : molecular line broadening (Jiang 'LB' or Zhou T3 BL column)
  shock   : other shock tracers (Jiang H2 / NIR / line ratio / IR colors; Zhou T3 'Other' only if H2 (not H2CO), line ratio,
            high-J CO, HCO+, CS, SiO, CH3OH maser, NIR/[FeII] or broad lines)
  ma      : morphological agreement / spatial correlation (Jiang 'MA' or Zhou T3 SC column)
  rc      : only rough coincidence (Jiang group '?')
Interaction strength:
  strong   = maser or lb or (ma and shock)  [Jiang's 'convincing' criteria]
  probable = ma or shock or Jiang group 'Y?'
  possible = rc / Jiang group '?'
  none     = not in either compilation
Tiers (PROPOSED):
  Y  age < 3 kyr and not strong                      (cutoff regime, separate analysis)
  H1 strong and a detected pion bump (PION)
  H2 strong
  H3 probable or possible
  C  H2/H3 but confused: PSR/MSP/PWN overlap (census) or Jiang type C (composite with PWN) or within 1.5 deg of the GC
     (Green type C alone is only flagged: Green does not separate PWN composites from thermal composites)
  L  no interaction evidence and confused (PWN / pulsar likely dominates)
  N  no interaction evidence, not confused (checked: absent from both compilations)
Action classes (D-026), what the user sees:
  hadronic  = H1 + H2 (use for the break -> D analysis; pion bump kept as a flag)
  uncertain = H3 + C  (could become hadronic after a specific check; the reason says which)
  excluded  = L + N + Y (not used for transport; the reason says why)
Outputs: results/tiers/hadronic_tiers.csv, results/tiers/jiang2010_table2.csv, and a comparison with the old
memory-based tiers (results/screening/hadronic_evidence.csv).

Usage (naima env, needs astropy): python -I scripts/hadronic_tiers.py <path to Jiang_2010.txt>
"""
import csv
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results/tiers"

PION = {  # detected low-energy pi0 bump / turnover, verified in the named local paper (DS-023)
    "G189.1+3.0": "Ackermann+2013 (Science 339, 807): pion-decay signature detected",
    "G34.7-0.4": "Ackermann+2013 (Science 339, 807): pion-decay signature detected",
    "G43.3-0.2": "H.E.S.S. Collaboration 2018 (A&A 612, A5): 304 MeV break, indicative of pi0 decay",
    "G49.2-0.7": "Jogler & Funk 2016 (ApJ 816, 100): pion bump detected",
}
HISTORICAL_AGE = {"G4.5+6.8": 0.42}  # Kepler, SN 1604 (historical); only age not in our files
HADRONIC_PREFERRED = {  # papers that prefer a hadronic model but do not claim a detected bump
    "G31.9+0.0": "Ergin+2014 (arXiv:1406.2179)",
    "G89.0+4.7": "HB 21 paper (arXiv:1902.06064)",
    "G349.7+0.2": "H.E.S.S. 2015 (arXiv:1412.2251)",
    "G23.3-0.3": "Castro+2013 (arXiv:1305.3623)",
    "G337.0-0.1": "Castro+2013 (arXiv:1305.3623)",
}


def key(s):
    m = re.match(r"G0*([0-9.]+)([+-])0*([0-9.]+)", s.strip().replace("−", "-"))
    return (round(float(m.group(1)), 1), round(float(m.group(2) + m.group(3)), 1))


def parse_jiang(txt_path):
    lines = open(txt_path, encoding="utf-8", errors="ignore").read().splitlines()
    i0 = next(i for i, l in enumerate(lines) if "Galactic SNRs in Physical Contact with MCs" in l)
    hdr = next(i for i in range(i0, i0 + 5) if "Evidence" in lines[i] and "Group" in lines[i])
    h = lines[hdr]
    c_type, c_ev, c_ref, c_grp, c_gam = (h.index(k) for k in ("Type", "Evidence", "Ref.", "Group", "-ray"))
    rows, cur = [], None
    for l in lines[hdr + 1:]:
        if l.strip().startswith(("10", "Note")) and "TABLE" not in l and not l.strip().startswith("G"):
            if l.strip().startswith("Note"):
                break
        m = re.match(r"^(G\d+\.\d+[+-]\d+\.\d+)", l)
        if m:
            name = m.group(1)
            other = l[len(name):c_type].strip()
            seg = l[c_type:c_ref - 2].strip()          # "<type> <evidence...>"
            ev = seg[len(seg.split()[0]):].strip() if seg else ""
            grp = l[c_grp - 2:c_gam - 4].strip()
            mm = re.search(r"\s(Y\?|Y|\?)\s", " " + l[c_ref - 2:] + " ")
            grp = mm.group(1) if mm else grp
            cur = dict(green=name.rstrip("g"), other=other, type=seg.split()[0] if seg else "", evidence=ev, group=grp)
            rows.append(cur)
        elif cur is not None and l.strip() and l[:c_type].strip() == "":
            cont = l[c_type:c_ref - 2].strip()
            if cont:
                cur["evidence"] += " " + cont
    return rows


def parse_zhou_t3(path):
    out = {}
    lines = [l for l in open(path, encoding="utf-8") if not l.startswith("#") and l.strip()]
    hdr = lines[0].rstrip("\n").split("\t")
    for l in lines[3:]:
        f = dict(zip(hdr, [x.strip() for x in l.rstrip("\n").split("\t")]))
        out[key(f["SNR"])] = f
    return out


def present(v):
    return v not in ("", "-", "L", None)


def load_fl16y():
    from astropy.io import fits
    d = fits.open(ROOT / "fermi/gll_psc_v41.fit")[1].data
    src, assoc = {}, {}
    for i in range(len(d)):
        info = dict(name=d["Source_Name"][i].strip(), assoc=str(d["ASSOC1"][i]).strip(), cls=str(d["CLASS1"][i]).strip(),
                    ra=float(d["RAJ2000"][i]), dec=float(d["DEJ2000"][i]))
        src[info["name"]] = info
        if info["assoc"]:
            assoc[info["assoc"]] = info
    return src, assoc


def sky_sep(ra1, dec1, ra2, dec2):
    r = math.radians
    c = math.sin(r(dec1)) * math.sin(r(dec2)) + math.cos(r(dec1)) * math.cos(r(dec2)) * math.cos(r(ra1 - ra2))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


FL16Y_SRC, FL16Y_ASSOC = {}, {}


def main(jiang_txt):
    global FL16Y_SRC, FL16Y_ASSOC
    FL16Y_SRC, FL16Y_ASSOC = load_fl16y()
    OUT.mkdir(parents=True, exist_ok=True)
    jiang = parse_jiang(jiang_txt)
    with open(OUT / "jiang2010_table2.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, ["green", "other", "type", "evidence", "group"])
        w.writeheader()
        w.writerows(jiang)
    jk = {key(r["green"]): r for r in jiang}
    zt3 = parse_zhou_t3(ROOT / "data/raw/snr_data_papers/Zhou_2023_tables/SNR_previous_studies.txt")
    census = {key(r["green_name"]): r for r in csv.DictReader(open(ROOT / "results/census/green_fermi_census.csv"))}
    page = json.load(open(ROOT / "results/screening/page/data.json"))
    old = {key(r["green_name"]): r for r in csv.DictReader(open(ROOT / "results/screening/hadronic_evidence.csv"))}
    rows = []
    for r in page["rows"]:
        k = key(r["green"])
        j, z, c = jk.get(k), zt3.get(k), census.get(k, {})
        ev = (j or {}).get("evidence", "")
        maser = ("OH maser" in ev) or (z is not None and present(z.get("OH-VLSR")))
        lb = bool(re.search(r"\bLB\b", ev)) or (z is not None and present(z.get("BL-VLSR")))
        zo = (z or {}).get("Other") or ""
        # Zhou 'Other' counts as a shock tracer only for shock-specific evidence (not HI SC/absorption, distances, RRLs)
        zshock = bool(re.search(r"H2(?!CO)|ratio|high-J|HCO\+|\bCS\b|SiO|CH3OH|NIR|Fe ?II|broad", zo))
        shock = bool(re.search(r"H2|NIR|ratio|IR colors|IR MA", ev)) or zshock
        ma = bool(re.search(r"\bMA\b", ev)) or (z is not None and present(z.get("SC-VLSR")))
        grp = (j or {}).get("group", "")
        if maser or lb or (ma and shock):
            strength = "strong"
        elif ma or shock or grp == "Y?":
            strength = "probable"
        elif grp == "?":
            strength = "possible"
        else:
            strength = "none"
        l, b = k
        lw = l - 360 if l > 180 else l
        gc = math.hypot(lw, b) < 1.5
        # D-027: PSR/PWN confusion only if the overlapping source is not an MSP and lies within the Green radius + 0.1 deg;
        # separately, flag remnants whose own (best) FL16Y source is classified as a pulsar
        psr_list, psr_ignored = [], []
        for pn in [x.strip() for x in (c.get("psr_pwn_names") or "").split(";") if x.strip()]:
            info = FL16Y_ASSOC.get(pn)
            if info is None:
                psr_list.append(pn)
                continue
            sep = sky_sep(info["ra"], info["dec"], float(c["ra"]), float(c["dec"]))
            rad = float(c["size_maj_arcmin"]) / 120
            if info["cls"].upper() == "MSP" or sep > rad + 0.1:
                psr_ignored.append(f"{pn} ({info['cls']}, {sep:.2f} deg from centre, radius {rad:.2f})")
            else:
                psr_list.append(pn)
        own = FL16Y_SRC.get(c.get("best_fermi", ""), {})
        own_is_psr = own.get("cls", "").upper() in ("PSR", "MSP")
        psr = "; ".join(psr_list)
        jtype = (j or {}).get("type", "")
        comp = jtype.startswith("C")                     # Jiang: C = composite (PWN); TC = thermal composite
        green_c = (c.get("type") or "").strip().startswith("C") and not j
        confused = bool(psr) or comp or gc
        age = r["age"]["t"] if r.get("age") else HISTORICAL_AGE.get(r["green"])
        in_zhou_cov = 1 < l < 230 and abs(b) < 5.5
        if age is not None and age < 3 and strength != "strong":
            tier = "Y"
        elif own_is_psr and strength in ("strong", "probable", "possible"):
            tier = "C"
        elif strength == "strong" and k in {key(x) for x in PION}:
            tier = "H1"
        elif strength == "strong":
            tier = "C" if confused else "H2"
        elif strength in ("probable", "possible"):
            tier = "C" if confused else "H3"
        else:
            tier = "L" if confused else "N"
        conf_txt = "; ".join(x for x in (f"own FL16Y source is a pulsar ({own.get('assoc')}, class {own.get('cls')}): needs off-pulse analysis" if own_is_psr else "",
                                         f"PSR/PWN overlap: {psr}" if psr else "", f"Jiang type {jtype} (composite with PWN)" if comp else "",
                                         "Galactic-centre region" if gc else "") if x)
        src = []
        if j:
            src.append(f"Jiang+2010 T2 (group {grp}: {ev})")
        if z:
            src.append("Zhou+2023 T3 (" + ", ".join(f"{n}={z.get(col)}" for n, col in
                                                   (("OH", "OH-VLSR"), ("BL", "BL-VLSR"), ("SC", "SC-VLSR"), ("other", "Other"))
                                                   if present(z.get(col))) + ")")
        o = old.get(k, {})
        # D-026: three action classes; the detailed tier becomes a reason
        cls, why = {"H1": ("hadronic", "strong cloud contact + detected pion bump"),
                    "H2": ("hadronic", "strong cloud contact"),
                    "H3": ("uncertain", "contact only probable/possible: fixable with Zhou survey text or new CO data"),
                    "C": ("uncertain", "contact, but its Fermi source is a pulsar: fixable with an off-pulse (phase-gated) analysis" if own_is_psr
                          else "contact, but PSR/PWN or Galactic-centre confusion: fixable by checking the overlap"),
                    "L": ("excluded", "no contact evidence; PSR/PWN/GC confused"),
                    "N": ("excluded", "no contact evidence in Jiang+2010 or Zhou+2023 T3"),
                    "Y": ("excluded", "young (< 3 kyr): acceleration cutoff regime, analysed separately")}[tier]
        rows.append(dict(green_name=r["green"], name=r["name"], cls=cls, cls_reason=why, tier=tier, old_tier=o.get("tier", "U"),
                         changed="yes" if o.get("tier", "U") != tier else "",
                         strength=strength, maser=int(maser), line_broadening=int(lb), shock_tracer=int(shock),
                         morph_agreement=int(ma), jiang_group=grp, in_zhou_t3=int(z is not None),
                         in_zhou_coverage=int(in_zhou_cov), pion_bump=PION.get(r["green"], ""),
                         hadronic_model_preferred=HADRONIC_PREFERRED.get(r["green"], ""),
                         confusion=conf_txt, age_kyr=age if age is not None else "",
                         flags="; ".join(x for x in ("young (< 3 kyr): feature may be an acceleration cutoff" if age is not None and age < 3 and tier != "Y" else "",
                                                      "Green type C but not in Jiang: PWN or thermal composite, check" if green_c else "",
                                                      ("PSR overlap ignored: " + "; ".join(psr_ignored)) if psr_ignored else "") if x),
                         evidence_sources=" | ".join(src) or "none in Jiang+2010 T2 or Zhou+2023 T3",
                         zhou_survey_note="not parsed (Zhou T1 / Appendix A)" if in_zhou_cov else "outside Zhou coverage"))
    with open(OUT / "hadronic_tiers.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    from collections import Counter
    print("Jiang rows parsed:", len(jiang), "| Zhou T3 rows:", len(zt3))
    print("new tiers:", Counter(r["tier"] for r in rows), "| classes:", Counter(r["cls"] for r in rows))
    for r in rows:
        if r["changed"]:
            print(f"  {r['green_name']:12s} {r['name'][:14]:14s} {r['old_tier']:2s} -> {r['tier']:2s} ({r['strength']}; {r['confusion'][:50]})")


if __name__ == "__main__":
    main(sys.argv[1])
