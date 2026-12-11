"""Build handoff/targets.csv for the 16-yr Fermi-LAT pipeline (D-024) from the screening page data and FL16Y."""
import csv
import json
from collections import Counter

import numpy as np
from astropy.io import fits

d = json.load(open("results/screening/page/data.json"))
cen = {r["green_name"]: r for r in csv.DictReader(open("results/census/green_fermi_census.csv"))}
cat = fits.open("fermi/gll_psc_v41.fit")[1].data
names = np.char.strip(cat["Source_Name"])
prio_val = {"G34.7-0.4", "G189.1+3.0"}
rows = []
for r in d["rows"]:
    c = cen.get(r["green"], {})
    fs = r["fermi"]
    ra = dec = ext = ""
    if fs:
        i = int(np.where(names == fs)[0][0])
        ra, dec = round(float(cat["RAJ2000"][i]), 4), round(float(cat["DEJ2000"][i]), 4)
        ext = str(cat["Extended_Source_Name"][i]).strip()
    p = 1 if r["green"] in prio_val else 2 if r["tier"] in ("H", "U") else 3   # D-026 classes: hadronic, uncertain
    others = [s.strip() for s in (c.get("fermi_sources", "") or "").split(";") if s.strip() and s.strip() != fs]
    notes = []
    if r["shared_with"]:
        notes.append("FL16Y source shared with " + "/".join(r["shared_with"]))
    if not fs:
        notes.append("no FL16Y counterpart in our census: TS map at the Green position")
    if r.get("inj"):
        notes.append("injection class: " + r["inj"]["cls"])
    if "pulsar" in (r.get("cls_reason") or ""):
        notes.append("own FL16Y source is a gamma-ray pulsar: do an off-pulse (phase-gated) SED, see brief section 5")
    if r.get("tev") and not r["tev"].get("consistent", True):
        notes.append("TeV inconsistent with a single GeV break")
    rows.append(dict(priority=p, green_name=r["green"], name=r["name"], tier=r["tier"], tier_detail=r.get("tier_detail", ""), screening_status=r["status"],
                     fl16y_source=fs, fl16y_extended_template=ext, ra_deg=ra, dec_deg=dec,
                     green_ra_deg=round(float(c["ra"]), 4) if c else "", green_dec_deg=round(float(c["dec"]), 4) if c else "",
                     green_size_arcmin=c.get("size_str", ""), other_fl16y_overlapping=";".join(others),
                     notes="; ".join(notes)))
rows.sort(key=lambda r: (r["priority"], r["green_name"]))
with open("handoff/targets.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print(Counter(r["priority"] for r in rows), sum(1 for r in rows if r["fl16y_extended_template"]), "extended")
