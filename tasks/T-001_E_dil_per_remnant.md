# T-001: Where does the "diluted tail" start for each remnant in the supervisor's table?

*Task description for an agent. Written 2026-11-27. Status: DONE 2026-11-28 (draft, awaiting review): see results/E_dil/summary.md.*

## Goal (one sentence)

For each of the 23 SNRs in the supervisor's table, estimate the energy above
which escaped protons have spread beyond the emitting gas (**E_dil**), under
several assumptions about diffusion after escape. Then say whether that energy
range is covered by Fermi-LAT and/or TeV data, i.e. **whether the slope that
measures δ is observable at all for that remnant.**

## Why

the supervisor's idea: above the break the spectrum steepens by Δq = 3δ/2 because
escaped protons are diluted, so the slope gives δ (the energy index of D).
That steepening only applies where the escaped particles have spread over a
region much larger than the gas, r_d ≫ R. Near the break they may still be
inside. If E_dil sits far above the break, beyond the data or where the flux
is too low, δ cannot be measured from that remnant. Background:

- `notes/2026-11-27_celli_note_reply.md` (points 2–3, scenarios A/B)
- `notes/2026-11-27_escape_dilution_explainer.md` (geometry, toy model, which
  R, injection caveat)

**Read both before starting.** Also read `CLAUDE.md` (provenance rules) and
`rationale.md` §2.

## Inputs

- `supervisor_documents/SNR_diffusion_and_escape_Cleaned_table.csv` (DS-007): t,
  d, R (min/max/nominal), m, E_br (11 of 23), log D_br.
- `results/supervisor_table/notes.md`: known issues. E_br is heterogeneous
  (photon vs proton break, breaks vs cutoffs); 9 sources have PSR/PWN
  confusion; the m rule has a step at 10⁴ yr.
- `scripts/toy_escape_model.py`: shell-source diffusion code (`f_inside`) that
  can be reused.

## Definitions to use (state them in the output)

- D after escape: D_out(E) = D_out,0 (E/10 GeV)^δ.
- r_d(E, τ) = √(4 D_out(E) τ). Take τ ≈ t (particles far above the break
  escaped long ago). Note this choice.
- **E_dil:** the energy where r_d(E, t) = R(t), i.e.
  E_dil = 10 GeV · [R² / (4 t D_out,0)]^(1/δ).
  If E_dil < E_max, dilution sets in right at the break: report
  E_dil = E_max and flag it.
- **E_max:** from the supervisor's draft, D_sh(E_max) = m²R²/[8(1−m)t]. This is
  log D_br in the table.

## Cases to compute (per SNR)

1. **Scenario A** (D after escape = D at the shock): E_dil/E_max =
   [2(1−m)/m²]^(1/δ), so E_dil = E_max × that ratio, for δ = 0.3, 0.5, 0.7.
   Because m is the dominant systematic, also give the result for
   m = 0.25, 0.4 and 0.5 instead of only the table's rule.
2. **Scenario B** (D after escape larger): E_dil from the formula above for
   D_out,0 = 10²⁶, 10²⁷, 10²⁸ cm²/s (at 10 GeV) and δ = 0.3, 0.5, 0.7.
3. **Thin-gas variant** (dense gas in a shell or cloud of thickness ℓ): the
   energy where r_d = ℓ, with ℓ = 0.1 R. Between this energy and E_dil the
   expected steepening is about δ/2 (1D dilution), not 3δ/2. Report it as a
   separate column.
4. **Optional check:** for 2–3 sources, compute E_dil with the exact
   shell-source fraction (`f_inside`, 50% threshold) instead of r_d = R, and
   report the difference.

Propagate the age and distance ranges from the table (min/max) at least as
min–max bounds on E_dil.

## Observability

- Convert to γ-ray energy with E_γ ≈ 0.1 E_p (state this).
- Coverage: Fermi-LAT about 0.1–1000 GeV in γ-rays; TeV instruments about
  0.1–100 TeV.
- For each SNR, note whether a published TeV spectrum exists (H.E.S.S., MAGIC,
  VERITAS, HAWC, LHAASO). **Mark every literature statement as verified (with
  reference) or unverified.** Do not invent references.
- Classify each SNR × case as:
  - **measurable:** E_dil within the covered range and at least about half a
    decade of coverage above it;
  - **marginal:** E_dil near the upper edge;
  - **not measurable:** E_dil above the coverage.
- **Stretch:** estimate the flux drop from E_br to E_dil (at least the
  power-law factor) and compare it with instrument sensitivity. Flag this as
  rough.

## Deliverables

- `results/E_dil/E_dil_table.csv`: one row per SNR × case, with inputs,
  E_max, E_dil (nominal, min, max) in proton and γ energy, coverage class,
  and TeV-data flag with reference.
- `results/E_dil/summary.md` (≤ 1 page): how many SNRs are measurable under
  each scenario; which are the best candidates; the main caveats (m, E_br
  heterogeneity, PSR/PWN confusion, gas geometry).
- One figure: E_dil (bands for the scenarios) vs SNR age, with E_max and the
  instrument coverage. Use the conventions in `scripts/plot_escape_explainer.py`.
- `scripts/compute_E_dil.py`: run with `python -I`; inputs are paths given as
  arguments.

## Rules

- Follow `CLAUDE.md`. Log actions in `provenance/timeline.md`. Do not mark
  decisions ACCEPTED (only the user or the supervisor can). Do not modify `data/raw/`
  or `supervisor_documents/`.
- Keep the γ-ray break and the proton break distinct everywhere.
- This is a feasibility estimate under stated toy assumptions, not a result
  about D. Say so in the summary.
- Questions for the user go at the end of the summary, not into assumptions.
