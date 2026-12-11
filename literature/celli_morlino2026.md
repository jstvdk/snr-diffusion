# Celli & Morlino 2026: "Investigating signatures of extinct PeVatron activity in supernova remnants IC 443 and W51 C"

arXiv:2609.35093v1 (submitted 2026-09-28, "submitted to A&A"; an A&A forthcoming PDF aa62084-26 also appears in search). *Notes written 2026-12-01 from the arXiv HTML v1, read by a web-fetch subagent (Secs. 1, 2, 4–7, Table 1, Fig. 1–2 captions). Figures were not read. Later versions were not checked.*

**Model**
- p_max(t): Eq. 1, p_max = p_M (t/t_Sed)^(−δ) for t > t_Sed.
- Escape time: t_esc(p) = t_Sed (p/p_M)^(−1/δ).
- Remnant evolution: Truelove & McKee.
- Interior gas: a Sedov profile (Eq. 3) for r < R_sh. γ-rays are computed only from the interior.
- Diffusion of escaping particles: homogeneous, D = χ D_Gal, with D_Gal = 10²⁸ (p/10 GeV)^(1/3) cm²/s. **The energy index 1/3 is fixed.**
- Grid: δ ∈ {1, 2, 3, 4}; χ ∈ {0.01, 0.03, 0.1, 0.3}. Injection p⁻⁴ or p⁻⁴·³. n0 = 10 cm⁻³.

**IC 443 best fit** (Table 1)
- Inputs: t = 8 kyr, d = 1.5 kpc, t_Sed = 551 yr.
- δ(p_max decay) = 3; χ = 0.3, **the largest value on the grid** (χ > 0.3 not discussed).
- p_M c ≈ 100–300 TeV; p_max(now) c ≈ 33–98 GeV; efficiency 1–2%.
- The break is the maximum energy of confined particles. The steepening above it comes from escaping particles.

**W51 C:** χ = 0.1.

**No second spectral feature** is discussed. The model shape above 100 GeV and the agreement with LHAASO above 30 TeV are not described in the text.

**Conclusions**
- Diffusion just outside the remnants is suppressed by 3–10× relative to the Galactic value.
- No PeVatron activity, active or extinct: p_M stays below 1 PeV.

**Relevance**
- Closeness score 3 for our IC 443 fit (same goal and model family, different free parameters).
- Their χ = 0.3 gives log D(260 GeV) = 27.95. Our uniform-gas fit at δ ≈ 1/3 prefers 27.1 and disfavours their value by Δχ² ≈ 34. Possible reasons:
  - our escape-history choice (we fix E_M = 1 PeV at 1.6 kyr);
  - interior gas profile (Sedov profile vs our uniform sphere);
  - injection slope fixed vs free;
  - TeV datasets (they use H.E.S.S. 2025, HAWC 2025 and LHAASO 2026; we use MAGIC/VERITAS plus the WCDA index);
  - age 8 vs 9.5 kyr.

**Fig. 1, read from the PDF** (page 6, 2026-12-01; read by eye, not digitised)
- The model curves show a steep drop at E_γ ≈ 30–200 GeV.
- Above that they flatten into a harder shoulder, roughly Γ ≈ 2.5 from ~0.3 to ~20 TeV, then cut off at ~30–100 TeV.
- The data (MAGIC, VERITAS, H.E.S.S., HAWC, LHAASO C0) at 0.2–2 TeV lie about 2–3× above the curves, most clearly in the left panel. The data follow Γ ≈ 3 from ~0.2 to ~30 TeV.
- So their best fit contains the "dip then hardening" shape that our thin-gas and fast-D cases predict. The current TeV data do not show this shape.
- No χ² or goodness-of-fit values are given.
