# After the talk: roadmap for understanding break scenarios and measuring D

*Written 2026-12-10 after the seminar of 2026-12-08. Builds on `2026-12-04_D1-D4_summary.md`, `2026-12-07_talk_script.md` (slides 20–30), `literature/T-002_prior_work.md`, `literature/celli_morlino2026.md`, `literature/chen2026.md` and `rationale.md` §2.*

## Where we are
- Done: D1–D4 and D4b (summary file). The talk covered all scenarios at the picture level. The guided derivations of Day 2 (Blocks B–E: G09, O10 s+β/α, O11, signatures, Celli 2019) were cut short by the deadline and never done as derivations.
- Project state before the talk: E_dil idea (T-001), prior-work check T-002 (no paper scores 4), IC 443 best-case fit (D-016). Open decisions with the supervisor: D-006 (E_br → D mapping), D-008 (novelty).
- Still open from the study plan: D1 numbers, D2 pieces 2.2–2.4 (low priority now).

## A correction to carry forward (slide 30)
Slide 30 said "most scenarios give D(E_br) ≈ ξR²/t". The scaling is right, but **two different D's hide in ξ**:
- escape from the precursor, D(E_br)/u = κR → D **at the shock** (D ≈ 0.016 R²/t for κ = 0.04, m = 0.4);
- leakage or arrival, √(4D t) ≈ L → D **in the surrounding medium** (D ≈ R²/4t).
Both scale as R²/t, so a population trend cannot tell them apart. In the Ohira main break and in Celli the break is **p_max(t)**, a parametrisation (p_M, δ_C), not D. D then enters only through the slope and sharpness above the break (that is how Celli & Morlino and Chen get χ). Only Gabici's bump and the geometric breaks (p_br,ext, p_br,2) measure the ambient D directly.

## Part I: the scenarios, one card each
For each: (1) what makes the break, (2) derive E_br, (3) derive Δs, (4) what E_br measures, (5) how E_br moves with age.

| # | Scenario | Break condition | Δs | Measures |
|---|---|---|---|---|
| S0 | still confined (young) | E = E_max(t) now | cutoff, not a step | acceleration (B, u, t) |
| S1 | Gabici: distant cloud | √(4D(E)(t−χ(E))) ≈ d | bump; right side −3δ_D/2 relative to injection | D·t/d² |
| S2 | Ohira: cavity wall (+ damping as the physical cause) | E_max at R = L₁/(1+κ) | β/α at p_br,1; then δ_D/2 → 3δ_D/2 geometric steps | cavity size (main); δ_D and D (second break) |
| S3 | Celli 2019: surrounding gas | E = p_max(t) now; escaped but nearby above | set by δ_C and D_out | age through p_max(t); D_out via the slope above |
| S4 | Malkov+2011: ion–neutral damping in the emitting gas | wave damping window | exactly 1 | B, ionisation, n_n (turbulence, not D) |

## Part II: from a break to D
- Which D (precursor vs ambient), which length (R, κR, d, L₁), which time (t vs t − t_esc).
- Population test: predicted E_br ∝ t^{x} in each scenario vs Suzuki+2022 x = −0.77 ± 0.23.
  - Per-source fits use p_max ∝ t^{−δ_C} with δ_C ≈ 2–4 (Celli & Morlino 2026: 3; Chen+2026: 1.8–3.9). If every remnant followed the same p_max(t), the population slope would be −δ_C. Exercise: derive x for S1, S2, S3 and compare. Population slope ≠ single-source evolution if p_M, n, B differ between remnants; quantify how much scatter that needs.
- Degeneracies: χ–δ_C, χ–age, χ–d (∝ d² through R), δ_D fixed at 1/3 in all recent fits.

## Part III: what is already done, and where to differ
Done (do not duplicate): Celli-type per-source fits of IC 443, W51C (Celli & Morlino 2026), W44, W28 (Chen+2026; MAGIC W44 2025): uniform D, δ_D = 1/3 fixed, age and distance fixed, χ ≈ 0.04–0.3.
Candidate directions (to discuss with the supervisor, none decided):
1. Population inversion: E_br and Δs for a homogeneous hadronic sample, D(E_br) per source with age and distance errors propagated, tested against the predicted age slopes of S0–S4.
2. Classify breaks by Δs (≈ 0.2, ≈ δ_D, 3δ_D/2, 1, cutoff) instead of assuming one mechanism.
3. Free δ_D: the second (geometric) break, Δs = δ_D, as the clean handle (T-002: Ohira+2011 predicted it for IC 443 and W51C; not tested since).
4. The tension between δ_C ≈ 3 in per-source fits and the population slope ≈ 0.8 (check first whether Suzuki+2022 or Shen+2026 already discuss it).
