#!/usr/bin/env python
"""Flag which cross-matched SNRs are already in the Suzuki+2022 sample (38 SNRs).

Usage:
  python -I compare_suzuki.py CENSUS_CSV SUZUKI_SAMPLE_CSV OUTDIR
Writes OUTDIR/census_vs_suzuki.csv (census + in_suzuki column) and prints the funnel
and the SNRs detected (tiers A-C) that are NOT in Suzuki, sorted by significance.
"""
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from astropy.table import Table

census_csv, suzuki_csv, outdir = sys.argv[1:4]
c = Table.read(census_csv)
s = Table.read(suzuki_csv)
suz = set(str(g) for g in s["green_name"])
missing = suz - set(str(g) for g in c["green_name"])
if missing:
    sys.exit("Suzuki names not in Green table: %s" % sorted(missing))

c["in_suzuki"] = [str(g) in suz for g in c["green_name"]]
Table(c).write(Path(outdir) / "census_vs_suzuki.csv", overwrite=True)

tiers = ["A_snr_class", "B_spp", "C_positional", "D_psr_pwn", "E_other_class_only", "F_none"]
print("| Tier | All | In Suzuki | Not in Suzuki |\n|---|---|---|---|")
for t in tiers:
    m = c["category"] == t
    print("| %s | %d | %d | %d |" % (t, m.sum(), (m & c["in_suzuki"]).sum(), (m & ~c["in_suzuki"]).sum()))

clean = np.array([str(x) == "True" for x in c["clean"]])
print("\n| Tier | Clean | Clean, not in Suzuki |\n|---|---|---|")
for t in tiers[:3]:
    m = (c["category"] == t) & clean
    print("| %s | %d | %d |" % (t, m.sum(), (m & ~c["in_suzuki"]).sum()))

new = c[np.isin(c["category"], tiers[:3]) & ~c["in_suzuki"] & clean]
new.sort("best_signif", reverse=True)
curv = np.nan_to_num(np.array(new["best_LP_SigCurv"], float))
sig = np.array(new["best_signif"], float)
print("\nClean, not in Suzuki, tiers A-C: %d; signif > 10: %d; signif > 10 and LP_SigCurv > 3: %d"
      % (len(new), (sig > 10).sum(), ((sig > 10) & (curv > 3)).sum()))
print("\n%-12s %-24s %-13s %6s %6s %5s %-4s %s" % ("green", "names", "tier", "signif", "curv", "Epk", "ext", "psr/pwn"))
for r in new:
    if float(r["best_signif"]) < 10:
        continue
    print("%-12s %-24s %-13s %6.1f %6.1f %5.1f %-4s %s" % (
        r["green_name"], str(r["other_names"])[:24].replace("--", ""), r["category"],
        float(r["best_signif"]), float(r["best_LP_SigCurv"]), float(r["best_LP_EPeak"]),
        "e" if str(r["best_extended"]) not in ("", "--") else "", str(r["psr_pwn_names"]).replace("--", "")))
