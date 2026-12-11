# T-001: Where does the diluted tail start? (summary)

*2026-11-28, Claude (task [T-001](../../tasks/T-001_E_dil_per_remnant.md)). **This is a feasibility estimate under toy assumptions. It is not a result about D.** Script: [compute_E_dil.py](../../scripts/compute_E_dil.py). Table: [E_dil_table.csv](E_dil_table.csv) (23 SNRs × 21 cases). Figure: [E_dil_vs_age.png](E_dil_vs_age.png). Per-source TeV and E_br notes: [source_meta.csv](source_meta.csv).*

**Definitions.**
- D_out(E) = D_out,0 (E/10 GeV)^δ is the diffusion coefficient after escape.
- r_d = √(4 D_out t). Here τ ≈ t, i.e. particles far above the break are assumed to have escaped long ago.
- **E_dil** is the energy where r_d = R: E_dil = 10 GeV [R²/(4tD_out,0)]^(1/δ). If this comes out below E_max, it is clipped to E_max and flagged.
- E_max comes from D_sh(E_max) = m²R²/[8(1−m)t] (DS-007 log D_br, which I reproduce to within 0.05 dex).
- **The table E_br is taken at face value as a proton energy.** For the 12 SNRs without one, E_max is *derived* from D_br with D_sh,0 = 10^25.8 cm²/s, the DS-007 mean.
- E_γ ≈ 0.1 E_p. Coverage: Fermi-LAT 0.1–1000 GeV, TeV instruments 0.1–100 TeV.
- **Classes:** *measurable* means E_γ,dil sits at least half a decade below the upper edge; *marginal* means it is within that half decade; *not measurable* means it is above the edge.

## Counts (23 SNRs; E_dil measurable / marginal / not measurable)

| Case | Fermi only | Fermi + TeV (in principle) | With existing data* |
|---|---|---|---|
| A, table m, δ = 0.3 / 0.5 / 0.7 | 2/3/18 · 6/4/13 · 15/3/5 | 12/3/8 · 23/0/0 · 23/0/0 | 9/3/11 · 15/1/7 · 21/2/0 |
| A, m = 0.25, δ = 0.5 | 5/3/15 | 18/1/4 | 11/1/11 |
| A, m = 0.5, δ = 0.5 | 10/2/11 | 23/0/0 | 15/1/7 |
| B, D_out,0 = 10²⁶, δ = 0.3 / 0.5 | 7/1/15 · 11/9/3 | 15/5/3 · 23/0/0 | 12/2/9 · 15/5/3 |
| B, D_out,0 ≥ 10²⁷, any δ | 19–22 measurable | 23/0/0 | 20–23 measurable |

\*"With existing data" uses TeV coverage only where a TeV spectrum overlaps the SNR (yes, confused or preliminary). Otherwise it uses Fermi only.

## What this says

1. **In scenario B, energy reach is not the limit.** With D_out,0 ≥ 10²⁷, E_dil ≤ E_max for 15 of 23 SNRs at δ = 0.5, and for all 23 at 10²⁸. The diluted regime then starts at the break. The toy model (explainer §3b) says the slope just above the break is a transient that is **steeper than 3δ/2**, so the 3δ/2 tail still needs about one decade or more above the break.
2. **In scenario A, Fermi alone is not enough.** With Fermi alone, 13 of 23 SNRs are not measurable at δ = 0.5. With TeV data all 23 are in range at δ = 0.5. At δ = 0.3 and m = 0.25, E_dil/E_max ≈ 4×10⁴, which puts E_dil above 100 TeV for 8 SNRs.
3. **Flux matters more than energy (rough).** I assumed a photon index of 2.7 between the break and E_dil. Under that assumption E²F falls by about 0.8 dex (m = 0.5, δ = 0.5), 1.9 dex (m = 0.25, δ = 0.5) and 3.2 dex (m = 0.25, δ = 0.3). A drop of more than about 2–3 dex below the GeV peak is likely below current TeV sensitivity. So in scenario A with δ ≲ 0.4, old (m = 0.25) remnants are probably not measurable even where the energy is "covered". I did not compare per-source fluxes with instrument sensitivities.
4. **Thin gas changes the picture (case 3).** With ℓ = 0.1R, E_thin ≤ E_max for **all** 23 SNRs in every case, because r_d(E_max) = 0.2–0.5R > 0.1R. If the emission comes from thin dense layers (W44, IC 443, W28 clouds), escaped particles leave the gas right at the break. Between E_max and E_dil the expected steepening is then about δ/2 (1D dilution), not 3δ/2. **This regime spans the whole Fermi–TeV window in scenario A.** A fitted slope there gives δ/2, or a mixture, not 3δ/2.
5. **The f_inside check** (W28, W51C, IC 443 at m = 0.4; δ = 0.5; [f_inside_check.csv](f_inside_check.csv)): with the exact shell-source fraction at a 50% threshold, E_dil is 0.68–0.72 × the analytic value in scenario A. In scenario B both methods agree (≈ E_max), but this is partly built in: freshly released particles are already ~50% outside the sphere (explainer §2), so the 50% threshold is ill-defined near E_max. In scenario A the check also has to extrapolate R ∝ t^m back to t_esc < 100 yr, which is unphysical. Treat it as "the analytic r_d = R is good to a factor ~1.5", nothing more.

## Best candidates

These are hadronic, have no PSR/PWN confusion, a table E_br, a verified TeV spectrum, and are measurable in most cases:
- **IC 443**: 20 of 21 cases measurable with existing data. E_dil,γ ≈ 0.4 TeV (A, δ = 0.5).
- **W28**: 19 of 21 cases measurable. E_dil,γ ≈ 0.7 TeV.
- **W51C**: 18 of 21 cases measurable. E_dil,γ ≈ 10 TeV, which needs LHAASO.

Next tier:
- **W44**: 20 of 21 cases measurable in energy, but the only TeV results are preliminary (ICRC/TeVPA 2025).
- **G349.7+0.2**: measurable in all 21 cases. It has an H.E.S.S. spectrum, but its E_max is derived.
- **W49B**: the E_br is doubtful (see caveats).

Not useful with existing data:
- **Puppis A**: H.E.S.S. gives only upper limits.
- **The PSR/PWN-confused 9** (G78.2, HB21, G205.5, G291.0, G292.0, G326.3, CTB 37A, Kes 73, RCW 103) until the TeV emission is attributed. W30 and W41 also have TeV sources with a disputed association.

## Main caveats

- **m** is the dominant systematic in scenario A. E_dil/E_max = [2(1−m)/m²]^(1/δ) runs from 16 (m = 0.5) to 580 (m = 0.25) at δ = 0.5. For m = 0.5, E_max(t) ∝ (R²/t)^(1/δ) is constant in time, so "far above the break means escaped long ago" (τ ≈ t) has no basis within a pure m = 0.5 phase.
- **E_br heterogeneity.**
  - W51C: the table has 180 GeV, but the LHAASO paper (arXiv:2407.00624, verified) quotes a proton break of about 200 TeV or a cutoff of about 400 TeV. If the true E_p,max is about 200 TeV, scenario A gives E_dil ≈ 10⁸ GeV, which is not measurable. Scenario B is unaffected.
  - W49B: the table has 2530 GeV, while H.E.S.S.+LAT find breaks at 0.3 and 8.4 GeV.
  - Puppis A: the table has 1000 GeV, but H.E.S.S. finds a cutoff below 450 GeV, which conflicts if this is a γ-ray energy.
  - If any table E_br is a γ-ray break, E_p,max (and scenario A's E_dil) moves up by ×10.
- **Derived E_max** for 12 SNRs depends on assuming a universal D_sh,0 = 10^25.8. That value came from δ = 0.3 and is reused here for all δ. For G023.3−0.3 it gives E_max ≈ 0.1 GeV, which is unphysical.
- **Ages and distances** enter E_dil as (R²/t)^(1/δ). The ranges therefore span several decades for poorly constrained ages (G291.0, HB21, G205.5).
- **Literature:** TeV statements are marked verified (I found the paper in a web search on 2026-11-28 and read its abstract or metadata, not the full text) or unverified (no search done, or nothing found). See source_meta.csv.

## Questions for the user / the supervisor

1. Is each table E_br a proton or a γ-ray energy, and a break or a cutoff? W51C (180 GeV vs ~200 TeV), W49B and Puppis A matter most here.
2. Should the thin-gas δ/2 regime be part of the model? For interacting SNRs it covers the whole observable window in scenario A.
3. Is the scenario-A flux drop (≈ 2–3 dex for old SNRs) acceptable as a "not measurable" criterion? If so, I would add per-source Fermi peak fluxes and instrument sensitivity curves.
