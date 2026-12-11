# S1 maths detours (paused 2026-12-10, come back later)

*Side-questions from working through notes/scenarios/S1_distant_cloud.html. The user did three steps, then asked to pause and move to S2.*

## 1. Computing χ(E) = t_Sed (E/E_MAX)^(−1/δ) without a calculator
- Write both energies in GeV first: 1 TeV / 5 PeV = 10³ / 5×10⁶ = 2×10⁻⁴ (not 5×10⁻³).
- Three-step recipe for any awkward power: (1) take the log of the base, (2) multiply by the exponent, (3) undo the log. Do not stop after step 2 (200 × 3.43 = 686 yr was this slip; the factor is e^3.43 ≈ 31).
- Signs: a small base has a negative log, the exponent −1/δ is negative, so the product is positive.
- Log rules: ln(ab) = ln a + ln b; ln(10ⁿ) = n ln 10. Memorise ln 2 ≈ 0.693, ln 10 ≈ 2.303, log₁₀ 2 ≈ 0.30, 10^0.5 ≈ 3.16.
- Shortcuts: 1/δ ≈ 2/5, so 5000^(2/5) = fifth root of 2.5×10⁷ ≈ 30; or count doublings (E_max drops ×5.6 per doubling of age).
- Results: χ(1 TeV) ≈ 6.2 kyr; χ(10 GeV) ≈ 40 kyr (exercise left open).

## 2. Where f = N/(4πDt)^{3/2} exp(−r²/4Dt) comes from
- Classic diffusion-equation solution (Fourier, Fick; Einstein/Smoluchowski for random walks). Gabici only rename R_d = √(4Dt) and start the clock at χ(E).
- Derivation in 1D: the only length is √(Dt), so f = N(Dt)^(−1/2) g(x/√(Dt)); substituting gives g' + ξg/2 = 0, so g ∝ exp(−ξ²/4); normalise with ∫exp(−ξ²/4)dξ = √(4π). 3D = product of three 1D solutions. (4πDt)^{3/2} = π^{3/2} R_d³.
- The 4 = 2 × 2: σ² = 2Dt per axis (the 1/2 of the Taylor expansion, because D is defined through Fick's law) times the 2 in exp(−x²/2σ²).
- Conventions: R_d = √(4Dt) is the 1/e radius; rms 3D radius √(6Dt) = 1.22 R_d; 1σ per axis √(2Dt). Papers differ by these order-one factors (our ξ).
- Validity: needs many scatterings, λ = 3D/c ≪ d. In Gabici's D, λ(1 PeV) ~ 100 pc, so PeV transport to a 50–100 pc cloud is near-ballistic.

## 3. Substitution in integrals
- x = r/R_d ⇒ r = R_d x, dr = R_d dx, r² = R_d² x²; limits unchanged.
- In ∫ f 4πr² dr the 4πr² dr is the volume of a thin shell; r² dr becomes R_d³ x² dx, which cancels the R_d³ in f, so the total N does not depend on R_d.

## Open exercises (from the S1 page and these detours)
- χ(10 GeV) with method 1 or the log route.
- S1 page steps 4 and 6 (peak radius 0.82d, peak height 0.41A/d³, travel-limited E_pk).
- λ = 3D/c at 10 GeV and 1 PeV; is the Gaussian trustworthy for a cloud at 50 pc?
- Redo the self-similar substitution (step 3 of the derivation); show the 3D product works; check ⟨x²⟩ = 2Dt.
- ∫₀^∞ exp(−r²/a²) dr = (√π/2) a.
- Two clouds at 20 and 60 pc: which has the harder spectrum below its peak, and which is brighter? Compare with W28 north vs south.
