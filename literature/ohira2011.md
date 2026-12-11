# Ohira, Murase & Yamazaki 2011: reading notes for the E_max / E_dil question

*Gamma rays from molecular clouds illuminated by cosmic rays escaping from interacting supernova remnants.* MNRAS 410, 1577; arXiv:1007.4869v3. PDF: `data/raw/T-002_papers/arXiv_1007.4869.pdf` (DS-013). Read by Claude on 2026-12-01 (task T-002 follow-up), sections 1–6 and Table 1, from pdftotext output. Equation numbers are the paper's; the two-column extraction garbled some formulas, so formula regimes below were cross-checked against the text and Table 1. Not read: the appendices, if any, and the references (Ohira+2010, Atoyan+1995, Aharonian & Atoyan 1996).

## Setup

- Spherical symmetry; **spatially uniform** D_ISM(p) = 10²⁸ χ (cp/10 GeV)^δ cm²/s outside the SNR (Eq. 14). No spatial variation of D.
- Escape: protons of momentum p leave the shock at t_esc(p) from radius R_esc(p), as a delta source on the shell (Eq. 5): q_s = N_esc(p) δ(r−R_esc(p)) δ(t−t_esc(p)) / 4πr². Solution for a shell source (Eq. 6): f_ext ∝ N_esc/(4π^{3/2} R_d R_esc r) [exp(−(r−R_esc)²/R_d²) − exp(−(r+R_esc)²/R_d²)], with R_d = √(4 D_ISM(p) (t − t_esc(p))).
- The emitting gas is a **cloud or cavity wall at L1 < r < L2** (not the SNR interior), with the volume-integrated spectrum F(p) of Eq. 7–9.
- Escape model (Ohira+2010): D(p_esc)/u_sh ≃ κ R_sh with κ = 0.04; p_max ∝ R_sh^−α (α = 6.5); N_esc ∝ p^−(s+β/α) (β = 1.2 here); R_esc(p) = (1+κ)R_Sedov (p/p_knee)^(−1/α); t_esc(p) = t_Sedov (p/p_knee)^(−5/2α).
- **Model 2** (the one fitted): the whole SNR shell hits the cavity wall at L1. Once ℓ_esc = L1 − R_sh < κR_sh, all particles with p < p_br,1 escape at the same time. So **p_br,1 is an arrival-at-the-wall break**, p_br,1 = p_knee [L1/((1+κ)R_Sedov)]^−α (Eq. 28), not an instantaneous E_max(t) of a free-expanding shock. Above p_br,1, R_esc(p) and t_esc(p) follow p_max(t).

## The three breaks

| Break | Definition | Physical meaning |
|---|---|---|
| p_br,1 | Eq. 28 | the escape break: CRs below it escape together and keep the shock slope s; above it N_esc ∝ p^−(s+β/α) |
| **p_br,ext** | R_esc(p) = R_d(p) | **finite-size source**: below it R_d < R_esc and the shell cannot be treated as a point; above it the source is point-like for the diffusion |
| **p_br,2** | L2 = R_esc(p) + R_d(p) (Eq. 10) | **finite emission zone**: above it the diffusion sphere is larger than the cloud and CRs leak out of the emitting volume (dilution) |
| p_cut | L1 = R_esc(p) + R_d(p) (Eq. 11) | low-energy cut-off: CRs below it have not yet reached the cloud |

The text says p_br,2 was already in Aharonian & Atoyan 1996 and that p_br,1 and p_br,ext are new in this paper (§5).

## Slopes (Eqs. 12, 23–24, 32–36)

The fraction of escaped CRs inside the emission zone is F/N_esc ∝ R_d^−3 for p > p_br,ext and p > p_br,2 (volume dilution), R_d^−1 R_esc^−1 for p_br,2 < p < p_br,ext, and unity between p_cut and p_br,2. With R_d ∝ p^(δ/2) this gives, in the proton spectrum:

- p > p_br,2 and p_br,ext (fully diluted): **F ∝ p^−(1.5δ + s + β/α) Δt(p)^−3/2**, with Δt = t − t_esc(p).
- between the two (shell source, partly diluted): F ∝ p^−(0.5δ + s + (β−1)/α) Δt^−1/2 (Eq. 35).
- p_br,1 < p < p_br,2 when p_br,2 > p_br,ext > p_br,1 (Eq. 36, the W51C ordering): **F ∝ p^−(s+β/α)**, i.e. escaped, not yet diluted, slope set by the escape history only.

In the notation of the T-001 / E_dil notes: the 3δ/2 tail, the δ/2 intermediate regime, the Δt^−3/2 escape-history factor (our (3/2β) t_esc/(t−t_esc) term) and the "escaped but not diluted" plateau all appear. p_br,1 plays the role of E_max and p_br,2 (or p_br,ext) the role of E_dil.

## Results for the four SNRs (Table 1, Figs. 1–4)

Common parameters: α = 6.5, β = 1.2, κ = 0.04, s = 2.2 (so s+β/α ≈ 2.38), R_Sedov = 2.1 pc, t_Sedov = 210 yr.

| SNR | δ | χ | L1 (pc) | L2 (pc) | t_age (kyr) | p_br,1 | p_br,2 | p_br,ext (GeV/c) |
|---|---|---|---|---|---|---|---|---|
| W51C | 0.22 | 0.1 | 14.7 | 23.7 | 31.5 | 13.1 | 124 | 21.6 |
| W28 | 0.19 | 0.9 | 18.5 | 26.9 | 63.0 | 2.96 | < 1.43 | < 1.43 |
| W44 | 0.40 | 1.0 | 12.4 | 16.2 | 23.1 | 39.8 | < 1.43 | < 1.43 |
| IC 443 | 0.62 | 0.01 | 11.5 | 14.7 | 23.1 | 62.9 | 2.93 | 151 |

(1.43 GeV/c is the π⁰ threshold.)

- **Gamma-ray breaks of all four are attributed to p_br,1.** Observed GeV breaks are 1–10 GeV (abstract), explained by the wind-bubble separation of ~10 pc (L1 ≈ 11–19 pc).
- **W51C and IC 443 have a second break above p_br,1**: p_br,2 = 124 GeV/c (W51C, finite emission zone, ratio to p_br,1 ≈ 9.5) and p_br,ext = 151 GeV/c (IC 443, finite source, ratio ≈ 2.4). The paper says "the model predicts second breaks seen around 30 GeV and 15 GeV, respectively (see figures 1 and 4)". Figs. 1 and 4 are photon spectra (E²dF/dE vs energy, with H.E.S.S., MAGIC and VERITAS points), so these are photon energies; the exact map from p to photon energy is not stated in the text I read.
- For W28 and W44 both second breaks are below the π⁰ threshold, so the spectrum equals the point-source solution (their Eq. 2).
- Main claim: the four SNRs can share one runaway-CR spectrum (s ≈ 2.2, s+β/α ≈ 2.38; s = 2.1–2.4 also acceptable), consistent with Galactic CR propagation models. The observed diversity of γ-ray spectra comes from five propagation/environment parameters (χ, δ, L1, L2, t_age).
- Fitted χ and δ differ from Galactic values (χ ∼ 1, δ ∼ 0.5) and between SNRs: δ = 0.19–0.62, χ = 0.01–1.0. The authors suggest runaway CRs amplify turbulence. They state the results on indices are "not conclusive yet" (four SNRs, several approximations). The fit procedure and uncertainties are not given in the text I read; parameter errors and δ–χ degeneracy are not discussed.

## What this means for our E_dil idea

1. The **concept is already there**: a break from escape (p_br,1), a separate break where the diffusion sphere overtakes the gas (p_br,2, p_br,ext), the 3δ/2 tail with the escape-history factor, the δ/2 intermediate regime, and an explicit prediction of a second break for W51C and IC 443 that TeV data should show.
2. **Differences:** (a) the emitting gas is a shell outside the SNR, not the SNR interior; (b) D_ISM is uniform and the same for escape and dilution (our "scenario A vs B", and a halo, are not explored); (c) p_br,1 is a wall-arrival break, not E_max(t) at the current age; (d) the model is evaluated by eye on 2010 data (MAGIC, VERITAS, H.E.S.S.), without LHAASO and without a statistical test of the second break; (e) no per-source target list, no ratio E_dil/E_max in terms of the shock deceleration index m.
3. **What survives as new:** the ratio and sky-map of E_dil/E_max across a population, its dependence on a halo or time-decaying D, interior gas, and a test with today's Fermi+TeV+LHAASO data.
