#!/usr/bin/env python
"""Cross-match Green's Galactic SNR catalogue with a Fermi-LAT source catalogue.

Matching rule (decision D-014):
  a Fermi source matches an SNR if its angular separation from the SNR centre is
      sep <= R_snr + r_fermi + MARGIN
  where
      R_snr   = half of Green's major-axis size (no position angle is given, so the
                ellipse is treated as a circle of its semi-major axis: conservative),
      r_fermi = Conf_95_SemiMajor for point sources, or the template Model_SemiMajor
                for extended sources (any overlap counts),
      MARGIN  = 0.1 deg.
  All Fermi classes are kept; pulsars/PWNe/SNR-class/unassociated sources are flagged.
  Independently, Fermi ASSOC1/ASSOC2 names are resolved to Green names
  (G-names + Green aliases + a small manual map) as a cross-check.

Usage:
  python -I crossmatch_green_fermi.py GREEN_DATA_HTML GREEN_NAMES_HTML FERMI_FITS OUTDIR
"""
import html
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import astropy.units as u
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.table import Table

MARGIN_DEG = 0.1
SNR_CLASSES = {"snr", "spp"}           # lower-cased CLASS1 values
PSR_PWN_CLASSES = {"psr", "msp", "pwn"}
UNASSOC_CLASSES = {"", "unk"}
SIG_BAND_SQRT_TS = 2.0                 # band counted as significant if Sqrt_TS_Band > 2
# Analysis-flag bits treated as disqualifying (4FGL definitions, from memory; verify for FL16Y):
#  1 = TS drops below 25 with alternative diffuse model; 4 = source/background < 10%;
# 14 = soft Galactic unassociated (likely spurious). Bits 3 and 5 are kept as warnings only.
SERIOUS_FLAG_BITS = (1, 4, 14)
SERIOUS_MASK = sum(1 << (b - 1) for b in SERIOUS_FLAG_BITS)

# Fermi association names that Green's alias list does not spell the same way.
MANUAL_ALIASES = {
    "HBH3": "G132.7+1.3", "HBH9": "G160.9+2.6", "SIM147": "G180.0-1.7",
    "VELAJUNIOR": "G266.2-1.2", "MONOCEROS": "G205.5+0.5", "TYCHO": "G120.1+1.4",
    "MSH17-39": "G357.7-0.1", "PUPPISA": "G260.4-3.4", "CYGNUSLOOP": "G74.0-8.5",
    "GAMMACYGNI": "G78.2+2.1", "CASA": "G111.7-2.1", "CASSIOPEIAA": "G111.7-2.1",
    # found unresolved in the first run (2026-10-16); Fermi labels name the SNR explicitly
    "W51C": "G49.2-0.7", "HBH21": "G89.0+4.7", "MSH15-56SNR": "G326.3-1.8",
    "KES73": "G27.4+0.0", "HESSJ1534-571": "G323.7-1.0",
}


def norm(name):
    """Normalise a source name for comparison: upper case, no spaces/brackets."""
    s = html.unescape(name).replace("−", "-")
    return re.sub(r"[\s()\[\]]", "", s).upper()


def gname_from_snr_label(s):
    """'SNR G150.3+04.5' / 'G150.3+4.5' -> 'G150.3+4.5' (strip zero padding)."""
    m = re.search(r"G\s*(\d+(?:\.\d+)?)\s*([+-])\s*(\d+(?:\.\d+)?)", s)
    if not m:
        return None
    return "G%.1f%s%.1f" % (float(m.group(1)), m.group(2), float(m.group(3)))


def parse_green(data_html):
    txt = Path(data_html).read_text(encoding="utf-8")
    version = re.search(r"<B>(\d{4} \w+ version)</B>", txt)
    pre = re.search(r"<PRE>(.*?)</PRE>", txt, re.S).group(1)
    rows = []
    for line in pre.splitlines():
        if 'HREF="snrs.G' not in line:
            continue
        gname = re.search(r'HREF="snrs\.(G[^"]+)\.html"', line).group(1)
        plain = html.unescape(re.sub(r"<[^>]+>", "", line))
        # l b RAh RAm RAs Decd Decm size type flux index [names...]
        m = re.match(r"\s*([\d.]+)\s+([+-][\d.]+)\s+(\d+)\s+(\d+)\s+(\d+)\s+([+-]?\d+)\s+(\d+)"
                     r"\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s*(.*)$", plain)
        if not m:
            raise ValueError("Cannot parse Green line: %r" % plain)
        l, b, rh, rm, rs, dd, dm, size, typ, flux, idx, names = m.groups()
        ra = 15.0 * (int(rh) + int(rm) / 60 + int(rs) / 3600)
        dsign = -1 if dd.startswith("-") else 1
        dec = dsign * (abs(int(dd)) + int(dm) / 60)
        size_clean = size.replace("?", "")
        parts = [float(x) for x in size_clean.split("x")]
        maj, minr = (parts[0], parts[0]) if len(parts) == 1 else (parts[0], parts[1])
        rows.append(dict(green_name=gname, l=float(l), b=float(b), ra=ra, dec=dec,
                         size_str=size, size_maj_arcmin=maj, size_min_arcmin=minr,
                         size_uncertain="?" in size, type=typ, flux_1ghz=flux,
                         spec_index=idx, other_names=names.strip()))
    return rows, (version.group(1) if version else "unknown")


def parse_green_aliases(names_html, green_rows):
    alias = {}
    for r in green_rows:
        alias[norm(r["green_name"])] = r["green_name"]
        for n in re.split(r",\s*", r["other_names"]):
            if n:
                alias[norm(n)] = r["green_name"]
    txt = Path(names_html).read_text(encoding="utf-8")
    for name, g in re.findall(r'<LI>(.*?):\s*<A HREF="snrs\.(G[^"]+)\.html"', txt):
        alias[norm(re.sub(r"<[^>]+>", "", name))] = g
    for k, v in MANUAL_ALIASES.items():
        alias[k] = v
    return alias


def resolve_assoc(name, alias, green_set):
    """Map a Fermi ASSOC string to a Green G-name, or None."""
    name = name.strip()
    # "X field" means the source merely lies in the field of X: not an association
    if not name or name.lower().endswith("field"):
        return None
    g = gname_from_snr_label(name)
    if g in green_set:
        return g
    return alias.get(norm(name))


def main(green_html, names_html, fermi_fits, outdir):
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    green, gver = parse_green(green_html)
    green_set = {r["green_name"] for r in green}
    alias = parse_green_aliases(names_html, green)

    hdul = fits.open(fermi_fits)
    cat = hdul[1].data
    ext = hdul["ExtendedSources"].data
    ext_radius = {n.strip(): float(r) for n, r in zip(ext["Source_Name"], ext["Model_SemiMajor"])}
    fver = hdul[0].header.get("VERSION", "?")

    fname = np.array([s.strip() for s in cat["Source_Name"]])
    extname = np.array([s.strip() for s in cat["Extended_Source_Name"]])
    cls = np.array([c.strip() for c in cat["CLASS1"]])
    assoc1 = np.array([a.strip() for a in cat["ASSOC1"]])
    assoc2 = np.array([a.strip() for a in cat["ASSOC2"]])
    is_ext = extname != ""
    r_fermi = np.where(is_ext,
                       [ext_radius.get(e, np.nan) for e in extname],
                       cat["Conf_95_SemiMajor"])
    r_fermi = np.nan_to_num(r_fermi.astype(float), nan=0.0)
    n_sig_bands = (np.nan_to_num(cat["Sqrt_TS_Band"]) > SIG_BAND_SQRT_TS).sum(axis=1)
    fermi_g = [resolve_assoc(a1, alias, green_set) or resolve_assoc(a2, alias, green_set)
               for a1, a2 in zip(assoc1, assoc2)]

    fc = SkyCoord(cat["RAJ2000"] * u.deg, cat["DEJ2000"] * u.deg)
    gc = SkyCoord([r["ra"] for r in green] * u.deg, [r["dec"] for r in green] * u.deg)

    pairs = []
    for i, r in enumerate(green):
        R = r["size_maj_arcmin"] / 2 / 60.0
        sep = gc[i].separation(fc).deg
        geom = sep <= R + r_fermi + MARGIN_DEG
        named = np.array([g == r["green_name"] for g in fermi_g])
        for j in np.where(geom | named)[0]:
            pairs.append(dict(
                green_name=r["green_name"], fermi_name=fname[j], sep_deg=sep[j],
                sep_over_Rsnr=sep[j] / R if R > 0 else np.nan, R_snr_deg=R,
                r_fermi_deg=r_fermi[j], geom_match=bool(geom[j]), name_match=bool(named[j]),
                fermi_assoc_green=fermi_g[j] or "", CLASS1=cls[j], ASSOC1=assoc1[j],
                ASSOC2=assoc2[j], extended=extname[j], c_source=fname[j].endswith("c"),
                Flags=int(cat["Flags"][j]), Signif_Avg=float(cat["Signif_Avg"][j]),
                SpectrumType=cat["SpectrumType"][j].strip(), PL_Index=float(cat["PL_Index"][j]),
                LP_Index=float(cat["LP_Index"][j]), LP_beta=float(cat["LP_beta"][j]),
                LP_SigCurv=float(cat["LP_SigCurv"][j]), LP_EPeak=float(cat["LP_EPeak"][j]),
                Energy_Flux100=float(cat["Energy_Flux100"][j]), n_sig_bands=int(n_sig_bands[j]),
                ASSOC_TEV=cat["ASSOC_TEV"][j].strip()))

    # How many Green SNRs each Fermi source overlaps (large templates cover several SNRs)
    n_snr_per_fermi = Counter(p["fermi_name"] for p in pairs if p["geom_match"])

    # Per-SNR census
    by_snr = {}
    for p in pairs:
        by_snr.setdefault(p["green_name"], []).append(p)

    census = []
    for r in green:
        ps = by_snr.get(r["green_name"], [])
        lc = [p["CLASS1"].lower() for p in ps]
        named = [p for p in ps if p["name_match"]]
        unassoc = [p for p in ps if p["CLASS1"].lower() in UNASSOC_CLASSES and p["geom_match"]]
        snrcls_other = [p for p in ps if p["CLASS1"].lower() in SNR_CLASSES and not p["name_match"]
                        and p["geom_match"]]
        psrpwn = [p for p in ps if p["CLASS1"].lower() in PSR_PWN_CLASSES]
        named_snr = [p for p in named if p["CLASS1"].lower() == "snr"]   # SNR (identified) or snr
        named_spp = [p for p in named if p["CLASS1"].lower() == "spp"]
        named_psr = [p for p in named if p["CLASS1"].lower() in PSR_PWN_CLASSES]
        # Evidence tiers, strongest first (see summary.md for definitions)
        if named_snr:
            category, rel = "A_snr_class", named_snr
        elif named_spp:
            category, rel = "B_spp", named_spp
        elif unassoc or snrcls_other or (named and not named_psr):
            category, rel = "C_positional", unassoc + snrcls_other + [p for p in named if p not in named_psr]
        elif named_psr:
            category, rel = "D_psr_pwn", named_psr
        elif ps:
            category, rel = "E_other_class_only", ps
        else:
            category, rel = "F_none", []
        best = max(rel, key=lambda p: p["Signif_Avg"]) if rel else None
        row = dict(r)
        row.update(
            category=category, n_match=len(ps), n_named=len(named),
            n_unassoc=len(unassoc), n_snrclass_other_name=len(snrcls_other),
            n_psr_pwn=len(psrpwn), psr_pwn_names=";".join(p["ASSOC1"] or p["fermi_name"] for p in psrpwn),
            classes=";".join(sorted(set(c or "-" for c in lc))),
            named_outside_geom=any(p["name_match"] and not p["geom_match"] for p in ps),
            fermi_sources=";".join(p["fermi_name"] for p in rel),
            best_fermi=best["fermi_name"] if best else "",
            best_signif=best["Signif_Avg"] if best else np.nan,
            best_extended=best["extended"] if best else "",
            best_SpectrumType=best["SpectrumType"] if best else "",
            best_PL_Index=best["PL_Index"] if best else np.nan,
            best_LP_SigCurv=best["LP_SigCurv"] if best else np.nan,
            best_LP_EPeak=best["LP_EPeak"] if best else np.nan,
            best_n_sig_bands=best["n_sig_bands"] if best else 0,
            best_Flags=best["Flags"] if best else 0,
            best_c_source=best["c_source"] if best else False,
            best_n_snr_shared=n_snr_per_fermi.get(best["fermi_name"], 0) if best else 0,
            clean=bool(best) and n_snr_per_fermi.get(best["fermi_name"], 0) <= 1
                  and not best["c_source"] and not (best["Flags"] & SERIOUS_MASK)
                  and len(psrpwn) == 0,
            best_ASSOC_TEV=best["ASSOC_TEV"] if best else "")
        census.append(row)

    # Reverse check: Fermi SNR/snr/spp sources not tied to any Green SNR
    matched_fermi = {p["fermi_name"] for p in pairs}
    orphans = [dict(fermi_name=fname[j], CLASS1=cls[j], ASSOC1=assoc1[j], ASSOC2=assoc2[j],
                    GLON=float(cat["GLON"][j]), GLAT=float(cat["GLAT"][j]),
                    extended=extname[j], Signif_Avg=float(cat["Signif_Avg"][j]))
               for j in range(len(cat))
               if cls[j].lower() in SNR_CLASSES and fname[j] not in matched_fermi]

    Table(rows=pairs).write(outdir / "green_fermi_pairs.csv", overwrite=True) if pairs else None
    Table(rows=census).write(outdir / "green_fermi_census.csv", overwrite=True)
    if orphans:
        Table(rows=orphans).write(outdir / "fermi_snrclass_unmatched.csv", overwrite=True)

    # Summary
    cnt = Counter(c["category"] for c in census)
    det = [c for c in census if c["category"] in ("A_snr_class", "B_spp", "C_positional")]
    lines = [
        "# Green x Fermi cross-match summary", "",
        "- Green catalogue: %s, %d SNRs" % (gver, len(green)),
        "- Fermi catalogue: %s (%s), %d sources" % (Path(fermi_fits).name, fver, len(cat)),
        "- Rule: sep <= R_snr(semi-major) + r_fermi(95%% ellipse or template) + %.2f deg" % MARGIN_DEG,
        "", "## Categories (one per SNR, strongest evidence wins)", "",
        "| Category | N | Meaning |", "|---|---|---|",
        "| A_snr_class | %d | Fermi CLASS1 = SNR (identified) or snr (associated), named to this SNR |" % cnt["A_snr_class"],
        "| B_spp | %d | Fermi CLASS1 = spp (SNR/PWN ambiguous, association by spatial overlap only), named to this SNR |" % cnt["B_spp"],
        "| C_positional | %d | No class SNR/snr/spp association, but unassociated/unk or SNR-class (other name) source(s) overlap |" % cnt["C_positional"],
        "| D_psr_pwn | %d | Named counterpart is a PWN or pulsar (emission likely not from the SNR shell) |" % cnt["D_psr_pwn"],
        "| E_other_class_only | %d | Only overlapping sources of other classes (pulsars, blazars, ...) |" % cnt["E_other_class_only"],
        "| F_none | %d | No Fermi source overlaps |" % cnt["F_none"],
        "", "## Among A + B + C (%d SNRs)" % len(det), "",
        "- with a PSR/MSP/PWN source overlapping: %d" % sum(c["n_psr_pwn"] > 0 for c in det),
        "- best source shared with other SNRs: %d" % sum(c["best_n_snr_shared"] > 1 for c in det),
        "- best source is a 'c' source (confused with diffuse): %d" % sum(bool(c["best_c_source"]) for c in det),
        "- best source has non-zero analysis Flags: %d" % sum(c["best_Flags"] != 0 for c in det),
        "- best source has serious Flags (bits %s): %d" % (SERIOUS_FLAG_BITS, sum(bool(c["best_Flags"] & SERIOUS_MASK) for c in det)),
        "- clean (not shared, not 'c', no serious Flags, no PSR/PWN overlap): %d" % sum(c["clean"] for c in det),
        "- best source extended: %d" % sum(bool(c["best_extended"]) for c in det),
        "- best source curved (LP_SigCurv > 3): %d" % sum(np.nan_to_num(c["best_LP_SigCurv"]) > 3 for c in det),
        "- best source curved (LP_SigCurv > 5): %d" % sum(np.nan_to_num(c["best_LP_SigCurv"]) > 5 for c in det),
        "- best source with >= 4 significant bands (sqrt(TS) > 2): %d" % sum(c["best_n_sig_bands"] >= 4 for c in det),
        "- associated SNRs whose named source lies outside the geometric radius: %d" % sum(c["named_outside_geom"] for c in census),
        "", "## Reverse check", "",
        "- Fermi SNR/snr/spp-class sources matching no Green SNR: %d (see fermi_snrclass_unmatched.csv)" % len(orphans),
    ]
    (outdir / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
