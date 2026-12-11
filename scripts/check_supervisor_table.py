#!/usr/bin/env python
"""Reproduce log D_br and log D_0 in the supervisor's table (DS-007) and cross-match it.

Usage:
  python -I check_supervisor_table.py SHEET1_CSV SUZUKI_SAMPLE_CSV CENSUS_CSV
Prints, per SNR, the table's log D_br next to the reconstructed value
  D_br = u_sh^2 t / (8 (1 - m)),  u_sh = m R / t,
i.e. the DSA acceleration time 8 D / u_sh^2 set equal to the deceleration time t / (1 - m).
The formula was found by reverse-engineering (P-0016); confirm it with the supervisor.
Also prints D_0 = D_br (E_0 / E_br)^delta, membership in Suzuki+2022, and the FL16Y census row.
"""
import csv
import re
import sys

import numpy as np

PC, YR = 3.09e18, 3.16e7          # constants as given in Sheet1
E0, DELTA = 10.0, 0.3             # GeV; as given in Sheet1

sheet_csv, suzuki_csv, census_csv = sys.argv[1:4]


def green_name(g):
    m = re.match(r"G(\d+\.\d)([+-])(\d+\.\d)", g.replace("−", "-"))
    return "G%.1f%s%.1f" % (float(m.group(1)), m.group(2), float(m.group(3)))


rows = [r for r in csv.reader(open(sheet_csv)) if len(r) > 30 and r[1].startswith("G")]
suz = {green_name(r["green_name"]) for r in csv.DictReader(open(suzuki_csv))}
cen = {r["green_name"]: r for r in csv.DictReader(open(census_csv))}

print("| Green | Name | m | logD_br table | model | err table | err model | E_br | logD_0 table | model "
      "| in Suzuki | FL16Y tier | LP_SigCurv | PSR/PWN overlap |")
print("|" + "---|" * 14)
res, d0 = [], []
for r in rows:
    g = green_name(r[1])
    tmin, tmax, t = map(float, r[14:17])
    rmin, rmax, R = map(float, r[21:24])
    m = float(r[24])
    u = m * R * PC / (t * YR)
    ld = np.log10(u**2 * t * YR / (8 * (1 - m)))
    err = np.hypot(np.log10(rmax / rmin), 0.5 * np.log10(tmax / tmin))
    ld0 = ld + DELTA * np.log10(E0 / float(r[26])) if r[26] else np.nan
    res.append(float(r[33]) - ld)
    if r[26]:
        d0.append(ld0)
    c = cen.get(g, {})
    print("| %s | %s | %.2f | %s | %.2f | %s | %.2f | %s | %s | %.2f | %s | %s | %s | %s |" % (
        g, r[2], m, r[33], ld, r[34], err, r[26] or "-", r[35] or "-", ld0,
        "Y" if g in suz else "-", c.get("category", "?"), c.get("best_LP_SigCurv", "")[:5],
        c.get("psr_pwn_names", "")))

print("\nmax |table - model| in logD_br: %.3f" % np.max(np.abs(res)))
print("logD_0 (N=%d): mean %.2f, std %.2f" % (len(d0), np.mean(d0), np.std(d0, ddof=1)))
