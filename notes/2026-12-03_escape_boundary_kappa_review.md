# Escape boundary ℓ = κR and E_max(t) in SNR shocks: literature review

*Written 2026-12-03 (literature-review subagent, prompt from the main session). Method: arXiv abstract pages and, where marked, full texts (pdftotext in the session scratchpad) for each paper. Tags: **VERIFIED** = I opened the arXiv page (abstract level) or the full text and confirmed the claim I attribute; "full text" is added when I read the relevant passage. **UNVERIFIED** = from memory, from a search-result snippet, or second-hand through another paper; the tag says which. Equation numbers are quoted only where I saw them. Statements marked **[inference]** are my own back-of-envelope arithmetic, not from any paper.*

---

## 1. Summary

- **ℓ is a modelling device, not a derived quantity.** Every paper that uses a free-escape boundary (FEB) says so: Caprioli, Amato & Blasi 2010 write that its position "is not easily calculated from first principles and it is usually assumed to be a given fraction of the radius of the shock"; Celli et al. 2019 state that a complete self-consistent description of p_max(t) "does not exist yet". (VERIFIED, full text.)
- **Values in use span a factor of ~10–25.** Typical choices: ℓ = 0.1 R_sh (Caprioli, Blasi & Amato 2009; Diesing 2023), 0.15 R_sh ("the more popular choice", Caprioli+ 2010), ℓ ~ R_sh (Zirakashvili & Ptuskin 2008; Caprioli+ 2010 as the alternative), κ = 0.04 (Ohira+ 2011, from the project note). Telezhinsky+ 2012 deliberately drop the notion of an escape boundary. The justification is almost always geometric/"extent of the precursor", not a measured or computed turbulence profile.
- **The temporal behaviour is where the models really differ, and it is not set by κ.** Phenomenological E_max ∝ t^-δ: Gabici+ 2009 δ ≈ 2.48 (chosen to span 5 PeV to 1 GeV across the Sedov phase); Ohira+ 2010 p_max ∝ R^-6.5 (a ≈ 2.5 "ad hoc", "phenomenologically required" to reproduce the Galactic CR spectrum from GeV to the knee); Celli+ 2019 δ free, with δ = 1/5 quoted as the "test-particle lower limit"; Bell+ 2013 derive E ∝ R^(1-2q-m/2), i.e. R^-2 in a Sedov remnant in uniform medium; Brose+ 2020 get a mild decline (20 to 5 TeV) over the whole ST phase for Bohm-like diffusion. The effective δ in the literature therefore spans ~0.2 to ~2.6.
- **Constant κ with Bohm diffusion gives δ = 1/5 in Sedov [inference]**, because E_esc ∝ B u R ∝ t^(-3/5+2/5) for fixed B. The steep phenomenological decline cannot come from κ = const; it must be carried by B_turb(t) (or an ℓ(t)/R that shrinks drastically). This is the cleanest way to state the open question.
- **Self-consistent models exist but each covers a different piece.** NRH + escape-current charge budget (Bell+ 2013; Schure & Bell 2013; Cristofari+ 2020/21; Diesing 2023) fixes E_max for ED/early-ST phases, but it is a global budget argument, not an ℓ(t). Alfvénic turbulence transport (Brose+ 2020) covers late phases without field amplification. Self-confinement of escaped CRs (Malkov+ 2013; Nava+ 2016, 2019; D'Angelo+ 2016, 2018) concerns what happens *after* escape and takes the release as input.
- **Telezhinsky, Dwarkadas & Pohl 2012 show that E_max(t) is model-dependent**: with a full transport treatment they find no Sedov-scaling drop as steep as Gabici+ 2009, and the result depends on the assumed Bohm-to-Galactic transition (their D1 vs D2 diffusion models). (VERIFIED, full text.)
- **Observations constrain E_max(t) only indirectly.** Fermi/MAGIC/LHAASO breaks in middle-aged SNRs (Suzuki+ 2022: E_br ∝ t^-0.77±0.23, 1.1–1.8 dex scatter; recent W44 analysis: E_max,now ≈ 40 GeV) and X-ray rim damping lengths of 1–5 % R in Tycho (Tran+ 2015) are the only handles on ℓ/R; they are degenerate with the unknown D_out around the SNR.
- **Recent applications still use the free-δ recipe** (Chen+ 2026; Celli & Morlino 2026, δ ∈ {1,...,4} grid), i.e. the field has not moved to a derived κ(t) as of late 2026.
- **Bottom line on novelty: the specific problem "predict ℓ(t)/R, or equivalently E_max(t) from B_turb(r,t), D(p,r,t) upstream, for ED to ST to post-adiabatic, validated against observed breaks" is open.** I found no paper that derives an effective κ(t) from first principles, and no paper that explicitly tabulates the scatter of κ across the literature. I did not find a paper that does exactly this, but my search was not exhaustive (no ADS full-text queries, only web search plus targeted arXiv fetches). Overlap risk is highest with the Blasi/Cristofari/Amato, Caprioli/Diesing, Bell/Reville/Schure, Brose/Pohl and Celli/Morlino groups (Section 6).
- **Caveat on the "ratio" argument**: the user's point that Ohira+ 2010 Eq. 17 implicitly needs ℓ not ∝ R is consistent with what I read: they write p_m^(esc)/p_m^(age) = (σ+1) ℓ/(u_sh t_age) and the text says escape matters only "if the shock evolves so that ℓ ≪ u_sh t_age". They do not discuss whether ℓ scales with R. Their worked example is ℓ ~ 10^-2 u_sh t_age ~ 0.04 pc. (VERIFIED, full text.) With κ constant the ratio is 20κ/m [your derivation; I re-derived it, it holds for E_age = (3/20) eBu²t/c]: for κ = 0.04 the ratio is 2 in Sedov (m = 2/5) and 0.8 for m = 1, so with Bohm D and constant κ and B, escape-limiting would only bind in the Sedov phase for κ < m/20 = 0.02 **[inference]**.

---

## 2. Notation map

| Symbol / name | Where | Meaning, and mapping to ℓ |
|---|---|---|
| ℓ, "upstream escape boundary", x = -ℓ | Ohira, Murase & Yamazaki 2010 (VERIFIED) | Distance ahead of shock beyond which upstream turbulence is negligible; boundary condition f(x = -ℓ) = 0; p_max from D(p)/u_sh ≈ ℓ |
| κ (ℓ = κR) | Ohira+ 2010/2011; project usage | Dimensionless ℓ/R_sh. Ohira+ 2011 use κ = 0.04 (project note, not re-checked) |
| x_0, "free escape boundary (FEB)" | Caprioli, Amato & Blasi 2010 (VERIFIED): f(x_0, p) = 0 with x_0 < 0 upstream | x_0 = ℓ (sign convention: shock at x = 0, downstream x > 0). Quoted values x_0 = R_sh and 0.15 R_sh |
| "L", free-escape boundary | Reville, Kirk & Duffy 2009 as quoted by Telezhinsky+ 2012 (VERIFIED second-hand; the paper itself UNVERIFIED); Zirakashvili & Ptuskin 2008 (L ~ R) | Same concept with symbol L. Not to be confused with L_1 (cavity wall) in Ohira+ 2011 |
| "escape" at fixed momentum (p_esc) instead of fixed position | Ellison & Bykov 2011 (VERIFIED): FEB imposed in momentum; Bell+ 2013 note that FEBs can be "in position or momentum" | E_max(t) as free function replaces ℓ; Telezhinsky+ 2012: "Emax is a free parameter used in lieu of a free-escape boundary" |
| ℓ_esc = L_1 - R_sh | Ohira+ 2011 (project note) | Finite-size version: ℓ = min(κR, L_1 - R); cavity wall at L_1 |
| L_esc | Simeon, Globus, Barrow & Blandford 2025 (VERIFIED, text): "characteristic upstream escape length, typically comparable to the shock radius" | Same concept in a UHECR-hierarchy model |
| p_max(t), E_max(t), p_esc(t) | Gabici+ 2009; Caprioli+ 2009; Celli+ 2019 | "Instantaneous maximum momentum"; escape occurs at p ≳ p_max(t). Caprioli+ 2010 distinguish p_esc(t) (λ(p_esc, B_2) ~ x_0 in the *downstream* field) from p_max(t) and note p_esc ≥ p_max |
| t_esc(p), R_esc(p) | Gabici+ 2009; Ohira+ 2010; Celli+ 2019 (Eqs. 9, 10 there) | Inverse of p_max(t): t_esc = t_Sed (p/p_M)^(-1/δ); R_esc = R_sh(t_esc) |
| "χ" | Ohira+ 2010 (VERIFIED) | **Not the diffusion suppression factor.** In Ohira+ 2010, χ is a running label for the epoch (taken as χ = R_sh) in the production rate N(p, χ). In Ohira+ 2011 and Celli+ 2019, χ = D_out/D_Gal (diffusion suppression). Same symbol, two meanings. |
| δ | Celli+ 2019: p_max ∝ t^-δ. Gabici+ 2009: p_max ∝ t^-δ. Ohira+ 2010: δ is something else (the log slope of the normalisation; "δ/α ≈ 0.03") | Beware: δ also denotes the diffusion index (D ∝ E^δ) in Ohira+ 2011 and in the project notes |
| α | Ohira+ 2010: p_max ∝ R_sh^-α, α = 6.5/(ab) | α ≈ 6.5 for a ≈ 2.5 (ad hoc), b = 2/5 |
| Upstream boundary in MC / hybrid codes | Vladimirov+ 2006; Ellison & Bykov 2011; Caprioli & Spitkovsky 2014; Simon+ 2024 | Box edge or imposed FEB; in hybrid sims it is the finite box, not a physical ℓ |
| "Precursor size", D(E_max)/u_sh | Caprioli & Spitkovsky 2014; Telezhinsky+ 2012 | Diffusion length of the highest-energy particles; coincides with ℓ when acceleration is escape-limited |
| Turbulence "damping length" | Tran+ 2015 (X-ray rims) | Downstream, not upstream, but often compared (1–5 % R) |

---

## 3. Values of κ / ℓ in the literature

All "VERIFIED" entries below were checked against text I read. A blank in the justification column means the paper gives none.

| Paper | ℓ or κ | Justification given | Tag |
|---|---|---|---|
| Caprioli, Blasi & Amato 2009, MNRAS, arXiv:0807.4259 | p_max(t) set "at each time by requiring that the diffusion length in the upstream section equals 0.1 R_sh(t)" | Fixed fraction; not argued in the passage I read | VERIFIED (full text) |
| Caprioli, Amato & Blasi 2010 (analytic NLDSA with FEB), arXiv:0912.2714 | x_0 general; position "related to poorly understood details ... especially the ability of particles to self-generate their own scattering centers" | Explicitly states FEB is a stand-in for the unknown self-generated turbulence extent | VERIFIED (full text) |
| Caprioli, Amato & Blasi 2010 (SNR contribution to Galactic CR spectrum), arXiv:0912.2964 | x_0 = R_sh and x_0 = 0.15 R_sh, the latter "the more popular choice" and said to "approximately correspond to the position of the contact discontinuity at the beginning of the ST phase"; "this ratio, however, increases with time and becomes of order 1 before the beginning of the radiative phase". Result: reaching the knee only for x_0 = R_sh | Geometric (CD position). Also writes that the FEB "is usually assumed to be a given fraction of the radius of the shock" and "an additional uncertainty is introduced by the fact that the shock dynamics changes in time" | VERIFIED (full text) |
| Zirakashvili & Ptuskin 2008, ApJ 678, 939, arXiv:0801.4488 | "N = 0 at z = -L" with "L being of the order of the supernova shock radius R" | Qualitative description of escape from a SNR | VERIFIED (full text) |
| Ptuskin & Zirakashvili 2005, A&A 429, 755, astro-ph/0408025 | No ℓ. Particles with p > p_max(t) "cannot be confined in the precursor" and run away; D(p) = D_0 ≪ R u_sh for p ≤ p_max. Says the efficiency of run-away from the SNR interior is uncertain | p_max(t) from the turbulence budget, with nonlinear (Kolmogorov-type) wave interactions and ion-neutral damping | VERIFIED (abstract + passages of full text) |
| Ohira, Murase & Yamazaki 2010, A&A 513, A17, arXiv:0910.3449 | Illustrative ℓ ~ 10^-2 u_sh t_age ~ 0.04 pc (to bring c p_max below 100 TeV with B ≳ 20 µG-type fields); general model has ℓ unspecified, p_max^(esc)(t) ∝ (t/t_Sed)^(-6.5/a) with a ≈ 2.5 "ad hoc", i.e. p_max ∝ R^-6.5 | α ≈ 6.5 "as a phenomenologically required value" to reproduce the GeV-knee CR spectrum | VERIFIED (full text) |
| Ohira, Murase & Yamazaki 2011, MNRAS 410, 1577, arXiv:1007.4869 | κ = 0.04, α = 6.5, ℓ = min(κR, L_1 - R) | Not re-derived; carried over from Ohira+ 2010 | VERIFIED for the paper (abstract page); the numbers κ = 0.04, α = 6.5 are from the project note literature/ohira2011.md (earlier read of the PDF, not re-checked by me) |
| Gabici, Aharonian & Casanova 2009, MNRAS, arXiv:0901.4549 | No ℓ. p_max ∝ t^-δ, anchored by p_max ~ 5 PeV at t = 200 yr and ~1 GeV at 5 × 10^4 yr, "requires δ ≈ 2.48" | "Because of these uncertainties, we adopt here a phenomenological approach" | VERIFIED (full text). Note: with the quoted endpoints I compute δ ≈ 2.8, not 2.48 **[inference]**; I did not resolve the difference (rounding of the endpoints, or a different anchor) |
| Ellison & Bykov 2011, ApJ 731, 87, arXiv:1102.3885 | FEB imposed in the stationary plane-shock NLDSA step; states that the plane-shock approximation gives essentially the same shock structure as a spherical one "if the specific mode of escape is unimportant". Escape described by E_max(t) | Cites Reville, Kirk & Duffy 2009 where the escape boundary sits where non-resonant wave growth and advection balance | VERIFIED (abstract + passages) |
| Vladimirov, Ellison & Bykov 2006, ApJ 652, 1246, astro-ph/0606433 | FEB as a Monte Carlo box boundary; I did not read its value | They find that higher B does not necessarily raise p_max because high-p particles sample the precursor where the field is weaker | VERIFIED (abstract only; boundary value not read) |
| Telezhinsky, Dwarkadas & Pohl 2012, A&A, arXiv:1112.3194 | Not an escape boundary: Bohm diffusion up to L = 2 R_SNR then Galactic D (model D1); in D2 the transition is at 5 % of R_SNR. "the boundary L is not a physical boundary in any sense, and does not denote an 'escape' boundary as in our previous work" | Explicit rejection of the FEB notion; E_max read off the escaped spectrum | VERIFIED (full text) |
| Brose, Pohl, Sushch, Petruk & Kuzyo 2020, A&A 634, A59, arXiv:1909.08484 | No ℓ. Bohm-like D in 5 µG field with exponential transition to Galactic D at 2 R_sh (following Telezhinsky+ 2012), or self-consistent Alfvénic turbulence with no field amplification; domain extends "to several tens of shock radii" | Two limiting cases (lower and upper limit on D) | VERIFIED (full text) |
| Cristofari, Blasi & Caprioli 2021, A&A, arXiv:2103.02375 | Test-particle f(p,t) "assuming a free escape boundary condition at some location upstream" (their Eq. 14); escape flux strongly peaked at p_max(t) | p_max(t) from CR-driven NRH amplification; I did not extract the ℓ value | VERIFIED (partial full text) |
| Diesing 2023 (ApJ), arXiv:2305.07697 | f vanishes at 0.1 R_sh upstream; D(E_max)/v_sh = 0.1 R_sh, with Bohm D gives E_max ∝ B² v_sh R_sh "equivalent to the age-limited scaling" | 0.1 R_sh = "roughly the extent of the swept-up ambient material behind the shock"; refers to Caprioli+ 2010b for discussion | VERIFIED (full text) |
| Celli, Morlino, Gabici & Aharonian 2019, MNRAS 490, 4317, arXiv:1906.09454 | No ℓ. p_max,0(t) = p_M (t/t_Sed)^-δ for t > t_Sed; δ "free parameter", bounded positive, δ = 1/5 "in the simple stationary test-particle approach", "purely ... a lower limit"; evolution of p_max in the ED phase "largely uncertain" | Phenomenological; Appendix A has a refined calculation (Schure & Bell 2013/2014 style, as in Cardillo+ 2015) | VERIFIED (full text) |
| Celli & Morlino 2026, arXiv:2609.35093 | Same recipe, grid δ ∈ {1,2,3,4}, χ ∈ {0.01,...,0.3}; IC 443 best fit δ = 3 | Abstract (read by me): "Understanding SNR contribution to PeV CRs requires a detailed modelling about how accelerated particles escape their shocks". Grid values from the project note | VERIFIED (title/abstract; model details from project note literature/celli_morlino2026.md) |
| Chen, Zhang, Xing, Liu & Zhou 2026, arXiv:2608.18954 | Celli+ 2019 / Ohira+ 2010 recipe | Abstract only on my side; model description from project note | VERIFIED (abstract) |
| Simeon, Globus, Barrow & Blandford 2025, arXiv:2503.10795 | L_esc "typically comparable to the shock radius" | UHECR hierarchy model; precursor length argument | VERIFIED (passage in full text; peripheral to SNR modelling) |
| Kamijima & Ohira 2021, PRD, arXiv:2107.05820 | Escape from a *perpendicular* region of a spherical shock: E_max,esc "several 10 TeV" for typical Ia SNRs without field amplification | Geometric: curvature of field lines, not ℓ/R | VERIFIED (abstract) |

**Observation about the table [inference]:** κ-type choices cluster at 0.04–0.15 for "geometric" models and at ~1 for models that want the knee. Nobody I found ties κ to a measured upstream field profile. The values are chosen so that the model reproduces either (a) the knee (large κ) or (b) a GeV break/CR slope (small κ or steep δ).

---

## 4. Physical models of escape and of E_max(t), by mechanism

### 4.1 Geometric / budget: escape current, NRH, charge conservation

- **Bell, Schure, Reville & Giacinti 2013, MNRAS 431, 415, arXiv:1301.7264 (VERIFIED, full text).** CR escape upstream is required to drive the field amplification that confines CRs; E_max is set by the *electric charge* carried by escaping CRs through a surface, not by an assumed boundary. For ρ ∝ R^-m and u_s ∝ R^-q they obtain T ∝ R^(1-2q-m/2) for the energy of escaping CRs: in the Sedov phase (q = 3/2, m = 0) T ∝ R^-2, with escaped spectrum index 2 (α_Sedov = 2) and a slightly less rapid fall (q = 4/3) matching α ≈ 2.2. They also note that FEBs "were introduced at an early stage" (Ellison+ 1981) and that "usually it is assumed that CR escape at a free escape boundary in position or momentum". This is the closest first-principles E_max(t); it does **not** give ℓ/R, and it applies only "while the magnetic field is being amplified by the NRH instability". Their conclusion: Cas A, Tycho and Kepler "may be expanding too slowly to accelerate cosmic rays to the knee at the present time".
- **Schure & Bell 2013, MNRAS 435, 1174, arXiv:1307.6575 (VERIFIED, full text).** Kinetic + NRH, with the escape current driving amplification. They note that Reville+ 2009 used the NRH growth to determine the FEB, "a popular concept" listed in many models, and that "both Hillas and Lagage-Cesarsky limits are less restrictive on E_max than the fact that an escape current is needed". Best candidates: young remnants in dense (red-supergiant) wind. The abstract page was found via search; I read the introduction and conclusion in the full text.
- **Cristofari, Blasi & Amato 2020, Astropart. Phys., arXiv:2007.04294 (VERIFIED, abstract).** Applies the NRH-limited p_max(t) to the Galactic population and finds that only rare very powerful core-collapse SNe reach the knee; for typical CC SNe "the Sedov phase begins too late".
- **Cristofari, Blasi & Caprioli 2021, A&A, arXiv:2103.02375 (VERIFIED, partial full text).** Same family of models for protons and electrons; the escape flux is peaked at p_max(t).
- **Diesing 2023, arXiv:2305.07697 (VERIFIED, full text).** Multi-zone semi-analytic model calibrated on hybrid simulations; fixed 0.1 R_sh FEB. SNRs reach PeV only if v_sh ≳ 10^4 km/s and escaping particles drive the amplification.
- **Zirakashvili & Ptuskin 2008, arXiv:0801.4488 (VERIFIED).** NRH + MHD simulations give E_max estimates for Cas A, Kepler, SN 1006, Tycho; escape modelled by N = 0 at distance ~R.

### 4.2 Wave damping and turbulence-limited p_max

- **Ptuskin & Zirakashvili 2005 (VERIFIED, abstract + passages).** The streaming turbulence in the precursor is limited by nonlinear (Kolmogorov-type) interactions and ion-neutral collisions, which makes p_max depend strongly on SNR age; the average injected spectrum is ~p^-2 above ~10–30 GeV/n during Sedov and E_max ≈ the knee (~4 × 10^15 eV), and the "knee may mark the transition from ejecta-dominated to adiabatic". This is the first derivation of a time-dependent p_max with damping, but it is a plane-shock formalism with L tied to R (their 2008 follow-up).
- **Ion-neutral damping, Malkov, Diamond & Sagdeev 2011, Nat. Commun. 2, 194, arXiv:1004.4714 (UNVERIFIED: search-result summary only).** Claimed: strong ion-neutral collisions around W44 steepen the proton spectrum by one power above E_br ≈ 7 GeV. The same claim is restated in Brose+ 2020 (VERIFIED, full text: "spectral steepening by exactly one power (Δs = 1.0)... particles above a break energy around 10 GeV can escape the shock precursor"), who add that it "overpredicts" the observed steepening.
- **Brose+ 2020, arXiv:1909.08484 (VERIFIED, full text).** Time-dependent code RATPaC: transport equations for CRs, Alfvénic turbulence, and hydro; 100 kyr evolution (ED, ST, early post-adiabatic). Results quoted from the text: for Bohm-like D in 5 µG the maximum energy falls from ~20 TeV to ~5 TeV; for self-consistent Alfvénic turbulence (no amplification, low injection) it "falls from 5 TeV to 10 GeV". Escaped CRs inside/around the SNR produce spectral breaks at 10–100 GeV. The two D prescriptions are explicitly "lower limit" and "upper limit", i.e. the paper brackets rather than predicts the turbulence.
- **Petruk, Bandiera, Kuzyo, Brose & Ingallinera 2026, A&A 709, A175, arXiv:2510.21988 (VERIFIED, abstract).** Acceleration at post-adiabatic shocks is more efficient than classical predictions; relevant for late-time E_max but not for ℓ.

### 4.3 Time-dependent transport with prescribed D profile

- **Telezhinsky, Dwarkadas & Pohl 2012 (VERIFIED, full text).** Solve one advection-diffusion equation for trapped and escaped CRs in type-Ia and core-collapse SNRs. Main claims relevant here: E_max(t) from fitting the escaped spectrum "does not show as rapid a decrease as predicted by Gabici et al. (2009)"; "our curves are more compatible with Ellison & Bykov (2011)"; particles leave during free expansion; "the evolution of E_max may also depend on the assumed diffusion model" and the CC-SNR trend with D2 "may be an artifact arising from our choice of transition boundary". Takes κ-like input (Bohm-to-Galactic transition at 2 R or 0.05 R) and finds E_max(t) depends on it.
- **Celli+ 2019 (VERIFIED, full text).** Escape history p_M (t/t_Sed)^-δ and the diffusion suppression χ outside; break appears if D_out is suppressed. Shows that the *shape* of the gamma-ray spectrum is controlled by δ and χ, so δ and χ are degenerate with any ℓ(t).
- **Celli & Morlino 2026 (VERIFIED, abstract)** and **Chen+ 2026 (VERIFIED, abstract)**: apply this to IC 443, W51C, W44, W28. Chen+ 2026 abstract: p_max ~ 100–300 TeV, injection index 4.2–4.3, D below Galactic. Celli & Morlino 2026 (project note): best-fit δ = 3 for IC 443 with χ = 0.3.

### 4.4 Self-confinement and non-linear diffusion of escaped CRs (post-release)

- **Malkov, Diamond, Sagdeev, Aharonian & Moskalenko 2013, ApJ 768, 73, arXiv:1207.4728 (VERIFIED, abstract + text).** Self-similar solution for the escaped CR cloud interacting with its own Alfvén waves; D_NL ≪ D_ISM for large field-line-integrated CR pressure Π; break at D_NL(p_br) ≈ z²/t. Takes the release as given.
- **Nava, Gabici, Marcowith, Morlino & Ptuskin 2016, MNRAS, arXiv:1606.06902 (VERIFIED, abstract).** Warm ionised/neutral ISM: within a few tens of pc of a SNR D drops by more than ~2; ~10 GeV particles stay affected for tens of kyr, ~1 TeV for a few kyr.
- **Nava, Recchia, Gabici, Marcowith, Brahimi & Ptuskin 2019, MNRAS, arXiv:1903.03193 (VERIFIED, abstract).** Hot ionised medium: escape radii/times ~100 pc, 2 × 10^5 yr below ~20 GeV; 35 pc, 14 kyr at 1 TeV; D suppressed by 5–10.
- **D'Angelo, Blasi & Amato 2016, PRD 94, 083003, arXiv:1512.05000 and D'Angelo, Morlino, Amato & Blasi 2018, MNRAS, arXiv:1710.10937 (VERIFIED, abstracts).** Near-source grammage and diffuse gamma-ray halos from self-confined CRs.
- **Relevance**: these models determine D_out(r, t) for escaped particles. They do *not* determine ℓ or p_esc(t) (the escape *onset*), which they take from the Sedov-type recipe. They do, however, show that D just outside the SNR is not independent of the escape history, which couples the two problems.

### 4.5 Kinetic / PIC / hybrid and Monte Carlo

- **Caprioli & Spitkovsky 2014 III, ApJ, arXiv:1407.2261 (VERIFIED, partial full text).** Hybrid simulations of non-relativistic shocks: confirm "for strong shocks Bohm diffusion in B_tot provides a reasonable description for the transport of particles of any energy"; "without any need to prescribe particle injection or escape"; if D were not far below Bohm-like in the amplified field E_max would be ≲ 10 GeV (stated in their introduction). The runs are planar, so there is no curvature scale and ℓ/R cannot be read off.
- **Haggerty & Caprioli 2020 I, Caprioli, Haggerty & Blasi 2020 II (arXiv:2008.12308 and 2009.00007 respectively; UNVERIFIED, from search results only)**: CR-modified shock simulations, steeper spectra from enhanced advection/escape probability.
- **Simon, Caprioli, Haggerty & Reville 2024, arXiv:2402.01048 (VERIFIED, abstract).** "Faux shock" hybrid set-up for late-time DSA in oblique shocks. The abstract says analytical E_max estimates struggle to match the knee energy.
- **Vladimirov, Ellison & Bykov 2006 (VERIFIED, abstract)** and **Ellison & Bykov 2011 (VERIFIED)**: Monte Carlo with imposed FEB; E_max(t) tabulated rather than derived.
- **Reville & Bell 2013, MNRAS, arXiv:1301.3173 (VERIFIED, abstract).** 3D hybrid MHD-kinetic precursor simulation; Bohm diffusion in the rms field is a realistic estimate for young-SNR acceleration timescales; the field is "disordered but not self-similar", implying energy-dependent, non-uniform transport in the precursor.

### 4.6 Geometry-based limits

- **Kamijima & Ohira 2021, PRD, arXiv:2107.05820 (VERIFIED, abstract).** E_max from escape in the perpendicular region of a spherical shock: "several 10 TeV" for Ia SNRs without amplification. Here "ℓ" is set by the geometry of the field lines rather than by turbulence.

### 4.7 What these do for κ(t) [inference]

- Only the Bell/Schure and Cristofari/Diesing lines deliver an E_max(t) that is not tuned to the CR spectrum; they do it through a global charge budget (NRH) rather than through ℓ.
- Nobody delivers an upstream profile B_turb(x, t) or D(p, x, t) out to ℓ and checks whether f(x = -ℓ) ≈ 0 is the right BC.
- The exponent range in §1 (0.2 to ~2.6 in t) is not a statistical scatter; it reflects different physics (B fixed vs B decaying, NRH vs resonant, with/without damping).

---

## 5. Observational constraints

| Observation | What it constrains | Caveats | Tag |
|---|---|---|---|
| Fermi-LAT pion-decay signature in IC 443 and W44 (Ackermann+ 2013, Science 339, 807, arXiv:1302.3307) | Hadronic origin of the GeV emission in middle-aged SNRs; proton break at a few hundred GeV | Bibliographic details confirmed from search results only; the break value was not checked | UNVERIFIED (bibliographic only) |
| Suzuki, Bamba, Yamazaki & Ohira 2022, ApJ, arXiv:2110.13304 | 38 SNRs: E_cut and E_br decline with age (the project note quotes t^-0.81±0.24 and t^-0.77±0.23); average E_max over the lifetime ≲ 20 TeV at 1 kyr; 1.1–1.8 dex object-to-object scatter, cause not identified | Abstract and project note only; fits in photon space; hadronic assumed | VERIFIED (abstract) |
| Zeng, Xin & Liu 2019, ApJ, arXiv:1811.12644 | 35 SNRs: break energy decreases with age, "may indicate escape of higher-energy particles" for old SNRs | Abstract only | VERIFIED (abstract) |
| MAGIC + Fermi-LAT W44 analysis (Abe et al. 2025, arXiv:2501.03889) | Time-dependent acceleration+escape model needs E_max ≈ 40 GeV now; "broken-shock scenario" for escape | Abstract only; the escape parametrisation inside was not read | VERIFIED (abstract) |
| Celli & Morlino 2026, Chen+ 2026 | IC 443/W51C/W44/W28: p_max(now) tens of GeV, original p_M ~ 100–300 TeV; D_out suppressed by factors ~3–10 | Model degeneracies (δ vs χ vs injection index) | VERIFIED (abstracts + project notes) |
| Parizot, Marcowith, Ballet & Gallant 2006, A&A, astro-ph/0603723 | X-ray rim thickness: B ≈ 250–500 µG (Cas A, Kepler, Tycho); D at highest electron energies ≈ 1–10× Bohm; the *current* stage cannot reach the knee | Electrons, loss-limited, uniform isotropic turbulence assumed | VERIFIED (abstract) |
| Tran, Williams, Petre, Ressler & Reynolds 2015, ApJ 812, arXiv:1509.00877 | Rims narrow with energy; joint radio+X-ray favours magnetic damping with damping length ~1–5 % of R and B ≈ 50–400 µG (Bohm) | Downstream damping length, not the upstream ℓ, but the only observational ℓ/R-like number I found; the order (a few percent) is *smaller* than the 0.1–0.15 R used for FEBs | VERIFIED (abstract) |
| Morlino & Caprioli 2012, A&A, arXiv:1105.6342 (Tycho) | NLDSA fit: protons to ≥ 500 TeV, B ~ 300 µG | Abstract does not discuss escape; the FEB treatment was not read | VERIFIED (abstract) |
| HAWC TeV halos (Abeysekara+ 2017, Science, arXiv:1711.06223) and López-Coto & Giacinti 2018 (MNRAS 479, 4526, arXiv:1712.04373) | Slow diffusion around middle-aged pulsars (≪ Galactic D) within ~25 pc | Pulsar/electron context; relation to SNR escape only by analogy | VERIFIED (abstracts) |
| Li, Giacinti, Liu & Xing 2024/25, γ Cygni, A&A, arXiv:2411.06730; Li+ 2026, G21.8-3.0, arXiv:2611.23744 | Trapped vs escaped CRs; D suppressed by several tens in a wind cavity | Abstracts only | VERIFIED (abstracts) |

**What these do and do not give:**

- The photon-space breaks measure a *combination* p_max(t_obs) and D_out; the project's own rationale (§2.2) notes the escape criterion D(E_br)/u = κR or leakage D = L²/4t, and the observational ratio of the two is not separable.
- No observation I found measures ℓ/R directly. The closest are the rim damping lengths (1–5 % R, downstream) and the TeV-halo extent (pulsars).
- The notable tension is qualitative: a "κ ≈ 0.1" FEB with constant B gives E_max(t) falling only as t^(-1/5) in Sedov, whereas the observed break energies fall as t^(-0.8) (Suzuki+, with large scatter). This is the same δ ≈ 1/5 vs δ ≳ 2 issue **[inference]**. Note that the observed E_br is also *not* E_max at the shock (Ohira+ 2011 interpret it as an arrival-at-cloud break), so the comparison is not clean.

---

## 6. Open problems and gap assessment

### 6.1 Consensus (what everyone agrees on)

1. Some CRs must escape upstream at the highest energies; the escape spectrum differs from the instantaneous shock spectrum (Gabici 2011 review, VERIFIED abstract; Celli+ 2019; Bell+ 2013).
2. E_max(t) decreases after the ejecta-dominated phase; the early peak is at ~t_Sed.
3. Escape and amplification are linked (Bell+ 2013; Caprioli+ 2010).
4. D just outside the SNR is suppressed relative to Galactic (Nava+; D'Angelo+; Celli+; Chen+; Li+; HAWC).

### 6.2 Disagreements

- **E_max(t) exponent**: ~0.2 (const B, const κ), ~0.8 in t (R^-2, Bell+ 2013), ~2.5–2.6 (Gabici+, Ohira+) or ~3 (Celli & Morlino 2026 best fit); mild decline in Brose+ 2020 and Telezhinsky+ 2012.
- **Where escape begins**: ED phase (Telezhinsky+; Bell+; Cristofari+) versus beginning of Sedov (Gabici+; Celli+).
- **Whether FEB is even the right concept**: Telezhinsky+ say no; Bell+ say it is "usually assumed" and replace it with a charge criterion; Drury (2011; UNVERIFIED, cited via Telezhinsky+) argues escape is probabilistic.
- **Size of ℓ/R**: 0.04 to ~1.

### 6.3 Not understood (as of this search)

- The upstream B_turb(x, t) and D(p, x, t) profile out to ℓ, including CR-driven resonant and non-resonant modes, pre-existing ISM turbulence, damping (ion-neutral, nonlinear Landau, turbulent), and curvature.
- The relation between ℓ, the precursor size D(E_max)/u_sh, and the downstream trapping/escape (p_esc vs p_max, Caprioli+ 2010).
- The link between ℓ(t) and the post-ST/radiative phases, where observed breaks are measured.
- Anisotropic escape (field-line geometry, filaments): Reville & Bell, Kamijima & Ohira, López-Coto & Giacinti (isotropy assumptions).
- The mapping from p_max(t) history to the *observed* gamma-ray break, which also depends on D_out and cloud geometry (Ohira+ 2011; Celli+ 2019).

### 6.4 Is "predict ℓ(t) / E_max(t) from first principles" solved?

**No, not as far as I could find.** Partial answers exist: (i) a charge/NRH budget E_max(R) for early times (Bell+ 2013; Schure & Bell 2013; Cristofari+ 2020/21; Diesing 2023), (ii) turbulence-damping-limited p_max(t) (Ptuskin & Zirakashvili 2005), (iii) transport codes with prescribed D (Telezhinsky+ 2012, Brose+ 2020). None delivers ℓ(t)/R together with validation against the observed middle-aged-SNR breaks.

### 6.5 What a new contribution would need (gap assessment)

1. **Derive or compute f(x, p, t) in the precursor of a spherical, decelerating shock** with a self-consistent upstream turbulence model (CR-driven resonant + NRH, damping), and *extract an effective κ_eff(p, t) = ℓ_eff/R* defined by a stated operational criterion (e.g. the location where the CR current or density falls below the threshold for confinement, or the x_0 that reproduces the full-model escape flux in a FEB calculation). The comparison "FEB model with x_0 = κR vs full model" is, as far as I could find, not done in the literature I read; Caprioli+ 2010 compare x_0 = R and 0.15 R only.
2. **Cover ED, ST and post-adiabatic** (Petruk+ 2026, Brose+ 2020 are the time-dependent codes closest to this) with explicit treatment of ion-neutral damping in partially ionised gas (needed for the W44/IC 443 regime), not only NRH-dominated young SNRs.
3. **Confront the resulting E_max(t) (or δ_eff) with the sample of breaks** (Suzuki+ 2022; Zeng+ 2019; Celli & Morlino 2026; Chen+ 2026). Because observed breaks are degenerate with D_out and cloud geometry, the test should be done at the level of the escaped spectrum plus D_out, not the break energy alone.
4. **Report κ_eff(t) as a function of environment** (density, B_0, ionisation) so that the scatter of 1.1–1.8 dex in Suzuki+ 2022 can be tested for an environmental origin.
5. **A cheap, publishable intermediate result**: an analytic scaling κ_eff(t) for the NRH-limited case, combining the charge condition of Bell+ 2013 with a Bohm precursor: since E_max ∝ R^(1-2q-m/2), compare with E_esc = 3eBκRu/c to read off the κ(t) that mimics it for a given B(t). This is a back-of-envelope step **[inference]** that I did not find in the papers I read; it must be checked against Bell+ 2013 App./Eq. 20 (I saw the scaling but not the full derivation) before being claimed as new.

### 6.6 Active groups (check overlap)

Based on authorship of the 2019–2026 papers I verified:

| Group (by authors) | Recent relevant work | Overlap risk |
|---|---|---|
| Blasi, Cristofari, Amato, Morlino, Caprioli, Celli, D'Angelo, Cardillo (Arcetri/GSSI/Rome/Chicago) | Cristofari+ 2020, 2021; Celli+ 2019; Celli & Morlino 2026 (Sep 2026); D'Angelo+ 2016, 2018 | **High**: same equations, same community, Celli & Morlino 2026 is two months old |
| Caprioli, Diesing, Haggerty, Simon (Chicago) | Diesing 2023; Simon+ 2024; Caprioli & Spitkovsky 2014; hybrid sims | **High** for kinetic derivation of E_max |
| Bell, Reville, Schure, Giacinti | Bell+ 2013; Schure & Bell 2013; Reville & Bell 2013; Giacinti with Li+ on γ Cygni/G21.8-3.0 (2024–26) | **High** for NRH/escape-current E_max(R) |
| Brose, Pohl, Sushch, Petruk, Telezhinsky, Dwarkadas | Brose+ 2020; Petruk+ 2026; Telezhinsky+ 2012 | **Medium-high**: time-dependent transport with turbulence, no amplification so far |
| Gabici, Nava, Marcowith, Recchia, Phan, Cristofari | Nava+ 2016, 2019; Cristofari+ 2026 (Oct 2026, radiative SNRs) | Medium: post-escape and radiative phase |
| Ohira, Murase, Yamazaki, Suzuki, Bamba, Kamijima | Ohira+ 2010, 2011; Suzuki+ 2022; Kamijima & Ohira 2021 | Medium: the observational E_max(t) sample and the escape-limited model |
| Mertsch, Stall, Loo | CREDIT (Stall+ 2024, 2025) | Low-medium: use E_max(t) as input to population signatures |
| Li, Giacinti, Liu, Xing; Zhang, Chen | γ Cygni, G21.8-3.0, W44/IC 443 modelling | Low-medium: individual-object phenomenology |

I could not check ADS citation lists for the very latest preprints (Nov–Dec 2026); a forward-citation check on Celli+ 2019, Telezhinsky+ 2012, Caprioli+ 2010 (0912.2964) and Bell+ 2013 is the first thing to do before committing.

---

## 7. Reading list (priority order)

1. **Caprioli, Amato & Blasi 2010, arXiv:0912.2964** (read §2 and the x_0 = R vs 0.15 R comparison). The clearest statement of what the FEB is and is not, plus the only place I found a numeric FEB comparison.
2. **Bell, Schure, Reville & Giacinti 2013, arXiv:1301.7264** (§ on the escape current and Eqs. 20–27). The first-principles E_max(R) that does not use ℓ; the benchmark for any new κ(t).
3. **Telezhinsky, Dwarkadas & Pohl 2012, arXiv:1112.3194** (§4.4 and Fig. 8). Direct demonstration that E_max(t) depends on how D(r) is modelled.
4. **Celli, Morlino, Gabici & Aharonian 2019, arXiv:1906.09454** (§2.3 and App. A). The standard modern recipe and its admitted limits.
5. **Ohira, Murase & Yamazaki 2010, arXiv:0910.3449** (Eq. 14–17 and §4.2). Where ℓ and α = 6.5 come from; the claim "ℓ ≪ u t" needs ℓ ∌ R.
6. **Ptuskin & Zirakashvili 2005, astro-ph/0408025** and **Zirakashvili & Ptuskin 2008, arXiv:0801.4488**. The damping-limited p_max(t) and the "L ~ R" prescription.
7. **Diesing 2023, arXiv:2305.07697** (§2.4). The most explicit modern justification of ℓ = 0.1 R and the link to the age-limited scaling.
8. **Brose+ 2020, arXiv:1909.08484** and **Celli & Morlino 2026, arXiv:2609.35093**. Time-dependent transport and the latest application to IC 443/W51C; check what they assume about E_max(t) and how it feeds into D_out.

---

## 8. Bibliography

Tags: V = VERIFIED, U = UNVERIFIED (reason in brackets). Journal details are given only where I saw them; otherwise "journal ref not checked".

**Escape-boundary and recipe papers**

1. Ohira, Y., Murase, K., Yamazaki, R. 2010, A&A 513, A17, arXiv:0910.3449. **V** (full text).
2. Ohira, Y., Murase, K., Yamazaki, R. 2011, MNRAS 410, 1577, arXiv:1007.4869. **V** (abstract; numbers κ, α from project note).
3. Gabici, S., Aharonian, F. A., Casanova, S. 2009, MNRAS, arXiv:0901.4549. **V** (full text; volume not checked).
4. Caprioli, D., Blasi, P., Amato, E. 2009, MNRAS, arXiv:0807.4259, "On the escape of particles from cosmic ray modified shocks". **V** (full text; volume not checked).
5. Caprioli, D., Amato, E., Blasi, P. 2010, Astropart. Phys., arXiv:0912.2714, "Non-linear diffusive shock acceleration with free escape boundary: analytical solution". **V** (full text; journal ref not checked).
6. Caprioli, D., Amato, E., Blasi, P. 2010, Astropart. Phys., arXiv:0912.2964, "The contribution of supernova remnants to the galactic cosmic ray spectrum". **V** (full text; journal ref not checked).
7. Ellison, D. C., Bykov, A. M. 2011, ApJ 731, 87, arXiv:1102.3885. **V** (journal volume from DOI 10.1088/0004-637X/731/2/87 seen on the abstract page).
8. Vladimirov, A., Ellison, D. C., Bykov, A. 2006, ApJ 652, 1246, astro-ph/0606433. **V** (abstract).
9. Telezhinsky, I., Dwarkadas, V. V., Pohl, M. 2012, A&A, arXiv:1112.3194. **V** (full text; volume not checked).
10. Zirakashvili, V. N., Ptuskin, V. S. 2008, ApJ 678, 939, arXiv:0801.4488. **V** (abstract + passage; volume from search result).
11. Ptuskin, V. S., Zirakashvili, V. N. 2005, A&A 429, 755, astro-ph/0408025. **V** (abstract + passages).
12. Ptuskin, V. S., Zirakashvili, V. N. 2003, A&A 403, 1, astro-ph/0302053 ("Limits on diffusive shock acceleration in supernova remnants in the presence of cosmic-ray streaming instability and wave dissipation"). **U** (title seen in a search result only).
13. Celli, S., Morlino, G., Gabici, S., Aharonian, F. A. 2019, MNRAS 490, 4317, arXiv:1906.09454. **V** (full text).
14. Celli, S., Morlino, G. 2026, arXiv:2609.35093 (submitted to A&A), "Investigating signatures of extinct PeVatron activity in supernova remnants IC 443 and W51 C". **V** (title/abstract; model details from project note).
15. Chen, S., Zhang, B. T., Xing, Y., Liu, S., Zhou, X. 2026, arXiv:2608.18954. **V** (abstract).

**Self-consistent / NRH / escape-current models**

16. Bell, A. R., Schure, K. M., Reville, B., Giacinti, G. 2013, MNRAS 431, 415, arXiv:1301.7264. **V** (full text; volume from a citing paper in a search result).
17. Schure, K. M., Bell, A. R. 2013, MNRAS 435, 1174, arXiv:1307.6575. **V** (full text; bibcode 2013MNRAS.435.1174S seen in search).
18. Reville, B., Bell, A. R. 2013, MNRAS, arXiv:1301.3173. **V** (abstract).
19. Cristofari, P., Blasi, P., Amato, E. 2020, Astropart. Phys., arXiv:2007.04294. **V** (abstract).
20. Cristofari, P., Blasi, P., Caprioli, D. 2021, A&A, arXiv:2103.02375. **V** (partial full text).
21. Diesing, R. 2023, ApJ, arXiv:2305.07697. **V** (full text).
22. Cardillo, M., Amato, E., Blasi, P. 2015, Astropart. Phys., arXiv:1503.03001. **U** (details from search-result summary only; not opened).
23. Petruk, O., Bandiera, R., Kuzyo, T., Brose, R., Ingallinera, A. 2026, A&A 709, A175, arXiv:2510.21988. **V** (abstract).
24. Brose, R., Pohl, M., Sushch, I., Petruk, O., Kuzyo, T. 2020, A&A 634, A59, arXiv:1909.08484. **V** (full text).

**Self-confinement / post-escape**

25. Malkov, M. A., Diamond, P. H., Sagdeev, R. Z., Aharonian, F. A., Moskalenko, I. V. 2013, ApJ 768, 73, arXiv:1207.4728. **V** (abstract + text).
26. Malkov, M. A., Diamond, P. H., Sagdeev, R. Z. 2011, Nat. Commun. 2, 194, arXiv:1004.4714. **U** (search-result summary only; claim restated and VERIFIED second-hand in Brose+ 2020).
27. Nava, L., Gabici, S., Marcowith, A., Morlino, G., Ptuskin, V. S. 2016, MNRAS, arXiv:1606.06902. **V** (abstract).
28. Nava, L., Recchia, S., Gabici, S., Marcowith, A., Brahimi, L., Ptuskin, V. 2019, MNRAS, arXiv:1903.03193. **V** (abstract).
29. D'Angelo, M., Blasi, P., Amato, E. 2016, PRD 94, 083003, arXiv:1512.05000. **V** (abstract).
30. D'Angelo, M., Morlino, G., Amato, E., Blasi, P. 2018, MNRAS, arXiv:1710.10937. **V** (abstract).
31. Gabici, S. 2011, "Cosmic ray escape from supernova remnants", Mem. S.A.It. (CRISM-2011), arXiv:1108.4844. **V** (abstract).

**Kinetic / hybrid / geometry**

32. Caprioli, D., Spitkovsky, A. 2014, ApJ, arXiv:1407.2261 (III, particle diffusion). **V** (partial full text).
33. Simon, E., Caprioli, D., Haggerty, C., Reville, B. 2024, arXiv:2402.01048. **V** (abstract).
34. Haggerty, C., Caprioli, D. 2020, arXiv:2008.12308, and Caprioli, D., Haggerty, C., Blasi, P. 2020, arXiv:2009.00007. **U** (IDs and one-line content from search results only).
35. Kamijima, S. F., Ohira, Y. 2021, PRD 104, 083028, arXiv:2107.05820. **V** (abstract; volume from DOI on abstract page).
36. Simeon, P., Globus, N., Barrow, K. S. S., Blandford, R. 2025, arXiv:2503.10795. **V** (passages; peripheral).

**Observations**

37. Suzuki, H., Bamba, A., Yamazaki, R., Ohira, Y. 2022, ApJ, arXiv:2110.13304. **V** (abstract; fits from project note).
38. Zeng, H., Xin, Y., Liu, S. 2019, ApJ, arXiv:1811.12644. **V** (abstract).
39. Abe, S. et al. (MAGIC, Fermi-LAT) 2025, arXiv:2501.03889, W44. **V** (abstract).
40. Ackermann, M. et al. 2013, Science 339, 807, arXiv:1302.3307. **U** (bibliographic details from search results; page not opened).
41. Parizot, E., Marcowith, A., Ballet, J., Gallant, Y. A. 2006, A&A, astro-ph/0603723. **V** (abstract).
42. Tran, A., Williams, B. J., Petre, R., Ressler, S. M., Reynolds, S. P. 2015, ApJ 812, arXiv:1509.00877. **V** (abstract).
43. Morlino, G., Caprioli, D. 2012, A&A, arXiv:1105.6342. **V** (abstract).
44. Abeysekara, A. U. et al. (HAWC) 2017, Science, arXiv:1711.06223. **V** (abstract).
45. López-Coto, R., Giacinti, G. 2018, MNRAS 479, 4526, arXiv:1712.04373. **V** (abstract).
46. Li, Y., Giacinti, G., Liu, S., Xing, Y. 2025, A&A, arXiv:2411.06730. **V** (abstract).
47. Li, Y., Giacinti, G., Su, Y., Zhang, X., Li, H., Chen, Y. 2026, arXiv:2611.23744. **V** (abstract).
48. Cristofari, P., Phan, V. H. M., Recchia, S., Gabici, S. 2026, arXiv:2610.08474. **V** (abstract; radiative-phase budget).
49. Stall, A., Loo, C. K., Mertsch, P. 2025, ApJL 980, L21, arXiv:2409.11012 (and arXiv:2507.07088). **V** (abstracts; peripheral).

**Cited only second-hand (not opened, UNVERIFIED)**

50. Reville, B., Kirk, J. G., Duffy, P. 2009 (FEB from non-resonant wave growth/advection balance): described by Ellison & Bykov 2011 and Telezhinsky+ 2012; **U** (paper not opened; no arXiv ID).
51. Drury, L. O'C. 2011 (escape is a random process): cited by Telezhinsky+ 2012 and Bell+ 2013; **U**.
52. Lagage, P. O., Cesarsky, C. J. 1983 (age-limited E_max, (3/20) eBu²t/c normalisation): from memory and cited in Bell+ 2013; **U**.
53. Bell, A. R. 2004, MNRAS (non-resonant instability): cited in several papers read; **U**.
54. Gabici, S. et al. 2019, IJMPD, arXiv:1903.11584 and Blasi, P. 2013, A&A Rev., arXiv:1211.4799 (reviews): IDs from search results only; **U** (not opened).

**Count (bibliography entries): 44 VERIFIED, 10 UNVERIFIED** (UNVERIFIED = entries 12, 22, 26, 34, 40, 50, 51, 52, 53, 54). Entries 34 and 54 each bundle two papers (both UNVERIFIED) and entry 49 bundles two Stall et al. versions (VERIFIED).

---

## Provenance (this review)

- Query set: web searches on "free escape boundary", Caprioli/Ohira/Bell/Cardillo/Celli/Brose/Nava/D'Angelo/Malkov/Ptuskin/Vladimirov/Zirakashvili/Cristofari/Diesing titles, observational (Ackermann, HAWC, X-ray rims). Only physics terms and paper titles/authors were used in queries.
- Full texts read with pdftotext from the session scratchpad `/private/tmp/claude-501/-Users-vdk-science/c9f8b12b-bbce-4cb7-93d5-8ab6f3493c47/scratchpad/p/` (downloads: 0801.4488, 0807.4259, 0901.4549, 1102.3885, 1407.2261, 2305.07697, 2503.10795, astro-ph/0408025, 1112.3194) and from WebFetch-saved copies (1909.08484, 1906.09454, 0912.2714, 0912.2964, 1301.7264, 1307.6575, 1207.4728, 0910.3449, 2103.02375). SHA-256 prefixes of the scratchpad downloads: 0801.4488 13d34d80; 0807.4259 2c248eeb; 0901.4549 aaf0ff49; 1102.3885 d32e64f9; 1407.2261 cd219a3a; 2305.07697 698741dc; 2503.10795 de25ec48; astro-ph/0408025 a5dc6896; 1112.3194 0d2dacf2. WebFetch copies: 1909.08484 b83e8afa; 1906.09454 4858182a; 0912.2714 1640ac57; 0912.2964 16a68dd3; 1301.7264 4cd1aae1; 1307.6575 834dcc1a; 1207.4728 0fad9b35; 0910.3449 863e830d; 2103.02375 4c550190.
- Project files read (not modified): literature/celli_morlino2026.md, chen2026.md, ohira2011.md, suzuki2022.md, environment_prior_work.md, rationale.md, notes/2026-11-27_celli_note_reply.md. No other project file was changed.
- Not done: ADS forward-citation searches, reading of Reville+ 2009, Drury 2011, Cardillo+ 2015 full text, and the hybrid-simulation FEB details in Vladimirov+ 2006.
