# Proton breaks from FL16Y bands + published TeV spectra: IC 443, W 51C, W 28

*2026-12-11, Claude. Rerun the same day with TeV inputs verified from the papers (DS-022): H.E.S.S. W 28 power law, MAGIC W 51C, and the LHAASO W 51C index. Script: [scripts/fit_catalogue_tev.py](../../scripts/fit_catalogue_tev.py). TeV inputs: `tev_*.csv` in this folder, with the status of every number. Outputs: [fits.csv](fits.csv), [summary.json](summary.json), [fits_catalogue_tev.png](fits_catalogue_tev.png). Settings: D-019 (PROPOSED). W 44 is in [../validation_catalogue_sed](../validation_catalogue_sed/summary.md).*

**Model.** The same as D-018: π⁰ decay from a smoothly broken power law in total proton energy, with w = 0.1. A is now free. TeV inputs enter as follows:
- each published power law contributes its normalisation at E₀ (with 20% cross-calibration added) and its index over the fitted range;
- "shape" variant: the TeV normalisations are dropped and only the indices are kept;
- single flux points are used directly (W 28).

Sampling: emcee, 40 walkers × 5000 steps. All E_b are **proton** energies.

| Source | Variant | E_p,br median (16–84%) | 95% | Δs median (95%) | s1 / s2 | χ²/ndof | Δχ² vs no break |
|---|---|---|---|---|---|---|---|
| IC 443 | Fermi only | 134 (58–337) | 29–596 | 0.76 (0.45–2.6) | 2.28 / 3.00 | 2.7/4 | 36 |
| IC 443 | **Fermi+TeV** | **128 (90–183)** | 63–258 | **0.80 (0.66–0.96)** | 2.27 / 3.06 | 4.6/9 | 152 |
| IC 443 | Fermi+TeV shape | 121 (76–185) | 48–280 | 0.72 (0.51–0.94) | 2.27 / 2.98 | 3.3/7 | 55 |
| W 51C | Fermi only | 209 (76–412) | 31–723 | 1.08 (0.45–2.9) | 2.33 / 3.40 | 2.3/4 | 22 |
| W 51C | **Fermi+TeV** (MAGIC + LHAASO index) | **35 (22–58)** | 16–105 | **0.58 (0.34–1.07)** | 2.14 / 2.72 | 7.7/7 | 37 |
| W 51C | Fermi+TeV shape | 31 (19–54) | 13–104 | 0.54 (0.27–1.04) | 2.14 / 2.68 | 6.1/6 | 22 |
| W 28 | Fermi only | unconstrained | 2.7–85000 | unconstrained | 2.65 / — | 8.2/4 | 0.7 |
| W 28 | Fermi+TeV (H.E.S.S. PL, verified) | unconstrained | 2.6–87000 | unconstrained | 2.65 / — | 8.2/6 | 1.9 |
| W 28 | Fermi+TeV shape | unconstrained | 2.8–90000 | unconstrained | 2.65 / — | 8.2/5 | 0.7 |

## Per source

- **IC 443.** The TeV data break the E_b–Δs degeneracy of the Fermi-only fit: the 95% range of E_p,br shrinks from a factor of 20 to a factor of 4, and Δs < 1 at 95%. Dropping the TeV normalisations gives the same answer, so the IACT normalisation (about 2× below the model at 0.4 TeV) and region mismatch are not driving it. Comparisons:
  - Abdo+2010 (69 GeV, unverified) lies at the lower 1σ edge.
  - Suzuki+2022 (8.1 GeV γ → about 80 GeV p) agrees.
  - Ackermann+2013 (~240 GeV) lies at about the 95% edge.
- **W 51C.** The TeV data move the answer, from a high, steep break (Fermi only) to E_p,br ≈ 40 GeV with a mild Δs ≈ 0.6. This agrees with Suzuki+2022 (3.5 GeV γ → about 35 GeV p). The DS-007 value "180" is in TeV (see below), so it is a different feature. Caveats:
  - The result rests on one MAGIC spectrum.
  - LHAASO enters only as a 2–20 TeV index (2.55 ± 0.09, from its LOG fit); its normalisation is 1.8× MAGIC. **The DS-007 '180 ± 45' is the LHAASO proton break in TeV** (BPL fit to Fermi + LHAASO, E_p,br = 180 ± 45 TeV), a maximum-energy feature, not the GeV break.
  - The MAGIC paper notes a PWN region that may contribute about 20% of the TeV emission.
  - A second FL16Y source, J1922.8+1413 ("W 51C field"), is not included and may share the remnant's flux.
- **W 28 (FL16Y J1801.3−2326e, north-east, HESS J1801−233).** **No break is detected**: Δχ² vs a single power law is 0.7 (2.9 with TeV). Above the pion bump the spectrum is a single soft power law with s ≈ 2.65 from GeV to TeV, as in Suzuki+2022, whose W 28 "break" is a hardening with a 2σ range of 1.2–530 GeV. The MCMC did not converge (τ ≈ 380 of 5000 steps) because the posterior is flat; read the W 28 rows as a non-detection, not as numbers. The fit quality is also mediocre (χ² 8.2/4), with structure in the 3–100 GeV bands. The H.E.S.S. input is now the published J1801−233 power law (k = 7.50 ± 1.11 × 10⁻¹³ at 1 TeV, Γ = 2.66 ± 0.27), whose slope matches the GeV slope; the earlier unverified points are no longer used.

## What this gives so far (4 sources, with W 44 from D-012)

| Source | E_p,br [GeV] | Δs | Needs TeV? |
|---|---|---|---|
| W 44 | 20 (16–28) | 1.5 (1.0–2.1, 95%) | no |
| W 51C | 35 (22–58) | 0.58 (0.34–1.07) | yes |
| IC 443 | 128 (90–183) | 0.80 (0.66–0.96) | yes |
| W 28 | no break detected | — | — |

- Δs already differs between sources: W 44 is near 1–2, IC 443 is below 1 at 95%, and W 51C is around 0.6. Under the D-017 classification this would argue against a single mechanism, but with three sources and one parametrisation **it is not yet a result**.
- **Lesson for the pipeline.** Above E_p,br of about 50 GeV the TeV spectra are required. The TeV inputs are now the weakest link (transcribed power laws, region mismatch, unverified numbers). Flux points with errors from the original papers would be better.
