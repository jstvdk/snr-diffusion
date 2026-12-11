# Step B: proton breaks from published flux points (D-023)

*2026-12-11, Claude. Script: [scripts/fit_published_sed.py](../../scripts/fit_published_sed.py). Output: fits_published.json, fits_published_IC443.png.*

## IC 443: the only source with tabulated, long-exposure points

The points come from LHAASO 2025, arXiv:2510.26112: Suppl. Table S3 (Fermi, 16.5 yr, 29 bins) and Table S2 (LHAASO C0). The model is the same as D-018; Fermi points get a 5% systematic floor.

| Data | E_p,br median (68%) | 95% | Δs (95%) | s1 | χ²/ndof | Δχ² vs no break |
|---|---|---|---|---|---|---|
| Fermi 16.5 yr (S3) | 107 (73–163) GeV | 53–237 | 0.95 (0.66–2.36) | 2.21 | 15.7/18 | 130 |
| S3 + LHAASO C0 (S2) | **81 (67–98) GeV** | 56–120 | **0.79 (0.72–0.88)** | 2.19 | 19.2/26 | 625 |

**Comparison:**
- FL16Y 8 bands alone gave a 95% range of 29–600 GeV; FL16Y + TeV gave 127 (94–173) GeV.
- Ackermann+2013 (verified 2026-12-11 from DS-023): p_br = 239 ± 74 GeV/c, s1 = 2.36 ± 0.02, s2 = 3.1 ± 0.1 (4 yr of data). Our value is about 2σ lower.

**Fine binning localises the break with Fermi alone.** That is the case for an own 16-yr analysis (D-024).

## Why step B stops here

Most dedicated Fermi papers on disk are from 2013–2019 and use 4–10 yr of data:
- Kes 17 Fig. 6 has 3 Fermi points.
- Kes 79, 3C 391, CTB 37A (ICRC) and HB 21 have raster figures.
- The W 44 MAGIC 2025 paper shows SEDs only for neighbouring sources NW and SE; W 44 itself appears only as fit parameters.

Those points are statistically weaker than FL16Y's 16-yr bands, so digitising them would add little. Vector extraction works (PyMuPDF; tested on Kes 17), but the fine-binned 16-yr SEDs will come from the AlmaLinux run instead (handoff/FERMI_LAT_16YR_SED_HANDOFF.md).
