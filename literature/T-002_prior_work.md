# T-002: Has anyone already done this? Prior work on spatially dependent D, escape and dilution around SNRs

*Claude, 2026-12-01, task [T-002](../tasks/T-002_lit_check_spatial_D_escape_models.md). Written for: the user and the supervisor, who will decide whether the 1D solver is worth building. Searches used generic physics terms only. Query log: [T-002_search_log.md](T-002_search_log.md). PDFs: `data/raw/T-002_papers/` (DS-013). Forward-citation lists: `literature/T-002_citations/` (DS-014).*

**Conventions.** δ_C is Celli's δ (time decay of p_max). δ_D is the energy index of D. "γ-break" and "p-break" are kept apart. Closeness: 0 unrelated, 1 one ingredient, 2 same physics/different goal, 3 same goal/different method or data, 4 essentially the same.
**Status.** *full text (§…)* = I read the stated parts of the full text with pdftotext, not every page. *abstract* = abstract (and for some, title/metadata) only. *unverified* = title seen in a citation list or a search snippet only.

## Verdict (read this first)

**No paper scored 4.** Nothing found does what the plan describes as a whole. Two papers score 3 on the *break structure* (Ohira+2011) and on the *objects and escape model* (Celli & Morlino 2026), and two more on the *solver class* (Telezhinsky+2012, SAETASS). Details per part:

| Part of the planned work | Status | Cite |
|---|---|---|
| Escape from R(t_esc(E)) with t_esc from E_max(t), Celli form | **Done** | Celli+2019; Celli & Morlino 2026 (2609.35093, IC 443 and W51C, full hydro, uniform D); Chen+2026 (2608.18954); MAGIC W44 (2501.03889) |
| Separate features for "escape from the shock" and "dilution in the gas", and slope steps of 3δ_D/2 and δ_D/2 above them | **Mostly done, in a static-D framework.** Ohira+2011 define p_br,1 (escape), p_br,ext (finite source size, R_d vs R_esc) and p_br,2 (finite emission zone, R_d vs L). Above them N ∝ p^−(1.5δ+…) and between them p^−(0.5δ+…). They predict second breaks for IC 443 (~15) and W51C (~30) | Ohira+2011 (1007.4869); Li & Chen 2012; Aharonian & Atoyan 1996 (not read) |
| Per-source map of where the diluted tail starts (E_dil), whether an instrument can reach it, and the comparison with E_max | **New in this form.** No paper tabulates E_dil per remnant or asks for a separate E_dil in the data. Caveats: Ohira+2011 give the ingredients and apply them to four sources; Celli & Morlino 2026 and Chen+2026 fit Fermi+TeV+LHAASO spectra of IC 443 and W51C with a model that contains the dilution implicitly (uniform D, δ_D = 1/3), so a good fit there already says the data allow it | none found |
| Reading the observed GeV break as E_dil (not E_max) | **Done by Li, Liu & Giacinti, but for a different feature.** Their "break" is a low-energy turnover of the cloud spectrum, 4D(E_b)T ≃ r_s, with N ∝ E^−(Γ+3δ_D/2) above. It is not a steepening between two power laws, and the cloud is at r_s ≈ R | Li+2024 (2408.09141); Li+2025 (2510.01340) |
| Spatially dependent D: two zones, halo, Galactic beyond | **Partly done.** Telezhinsky+2012 have D1 (Bohm inside and in the precursor, Galactic outside a transition radius) and D2 (smooth transition); RATPaC (Brose+2020/2021) computes D(r, t, p) self-consistently; Bao+2024 solve the self-generated D(z, t) in 1D. None fits real remnants with a prescribed two-zone or halo D | Telezhinsky+2012; Brose+2020/21; Bao+2024; Nava+2016/19; Malkov+2013 |
| Time-decaying suppressed halo as a free model component | **Partly done, physically.** Self-generated D(r, t) that relaxes after escape (Nava+2019, Bao+2024, Brose+2021). A phenomenological decaying halo fitted to data: not found | as above |
| Gas geometry varied (sphere, thin shell, cloud off the shell) | **Partly done.** Telezhinsky+2012: cloud or dense shell at 12 and 16 pc. Ohira+2011: cloud at L1–L2. Li & Chen 2012: finite thickness ΔR. Celli+2019: Sedov profile inside the SNR | those |
| Energy-dependent radial profiles (GeV vs TeV size) | **Partly done, generically.** Brose+2021 show projected profiles at 100 GeV and 3 TeV. Observationally: γ Cygni (MAGIC+Fermi 2010.15854, abstract only), IC 443 C0/C1 (LHAASO 2510.26112). No fit that turns size(E) into D(E) for a middle-aged SNR was found | Brose+2021; 2010.15854 |
| Clouds at known distances → D(E), δ_D | **Done with a point source and uniform D.** W28 (Gabici+2010, 1009.5291; Li & Chen 2012; Bao+2024; Chen+2026). A moving shell source plus spatially varying D with several clouds: not found | those |
| Breaking the δ_D–D degeneracy with morphology | **Not found.** Chen+2026 fix D ∝ p^1/3. Li & Chen 2012 fit p and δ_D together | none |
| E_br(t) of the 23-remnant sample vs a model, separating E_max(t) from E_dil(t) | **Half done.** Shen+2026 (2608.18481) reproduce the E_br(t) and α(t) trends with a one-zone, time-dependent proton model. Suzuki+2022 and Zeng+2019 supply the trend. Nobody separates E_dil | Shen+2026; Suzuki+2022 |
| Open, spherical, time-dependent, arbitrary D(t, r, p) solver | **A public code exists: SAETASS**, and it passes the checks needed for our use case. RATPaC is not public (stated by the SAETASS authors) | Q7, SAETASS section |

**Where the novelty actually sits** (my judgement): (i) a *measurement-oriented* use of a two-zone or halo D with an escape history, i.e. inverting γ-ray spectra and radial profiles of real middle-aged SNRs for D_out(E) at the break energy; (ii) the E_max vs E_dil test on Fermi+TeV data, which Ohira+2011 anticipated but nobody ran; (iii) the per-source E_dil target list and H.E.S.S./CTAO predictions. The solver itself is **not** new, and SAETASS may save most of the build.

**Confidence: medium.** Based on 15 web searches, forward citations of 10 key papers (INSPIRE), and full-text reads of the papers listed as such. **Not searched:** ADS and Semantic Scholar; Gamma-2024/2026, TeVPA and most ICRC-2025 proceedings by name; conference talks and theses; Chinese-language and Japanese-group preprints not on arXiv; the full text of the Aharonian & Atoyan 1996, Gabici+2009, Fujita+2009/2010, Ohira+2010, Li & Chen 2010 papers. The Li+2024 forward-citation list was empty (indexing lag), so recent citers of Li+ were found only through the other lists.

**Watch for the supervisor's related work.** I found no paper by Vink and collaborators on this topic. The only Vink hit was Kosenko, Blinnikov & Vink 2011 (CR diffusion in an SNR hydro code), which came through a search snippet and is **unverified**. This does not exclude a preprint in preparation.

## Table of papers and codes

| # | Reference | What it does | D(r, t)? | Escape history? | Gas geometry | Data fitted | Close | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | **Ohira, Murase & Yamazaki 2011**, MNRAS 410, 1577, arXiv:1007.4869 | CRs escaping a finite-size SNR illuminate a cloud; three breaks p_br,1, p_br,ext, p_br,2; slopes 1.5δ and 0.5δ steps | uniform D_ISM = 10²⁸χ(p/10 GeV)^δ | yes: R_esc(p), t_esc(p) power laws | cloud shell L1–L2, or small cloud | W51C, W28, W44, IC 443 (GeV; TeV where available) | **3** | full text (§2–4) |
| 2 | **Celli, Morlino, Gabici & Aharonian 2019**, MNRAS 490, 4317, arXiv:1906.09454 | analytic escape model, confined plus escaped inside the SNR | uniform χD_Gal | yes: p_max(t) ∝ t^−δ_C | Sedov profile inside; uniform ISM | none directly | 2 | full text (read earlier, DS-011; [celli2019.md](celli2019.md)) |
| 3 | **Celli & Morlino 2026**, arXiv:2609.35093 | same model with Truelove–McKee hydro, fitted to IC 443 and W51C: D_out/D_Gal = 0.3 and 0.1, δ_C = 3 | **no**: one homogeneous D, "both internal and nearby" | yes | Sedov profile, uniform CSM n0 = 10 | Fermi+IACT+LHAASO spectra, grid (δ_C, χ) | **3** (same sources, same escape model, other goal: PeV, ξ_CR) | full text (§1–6) |
| 4 | **Chen+2026**, arXiv:2608.18954 | MCMC fit of the Celli model to W51C, IC 443, W44, W28; χ = 0.04–0.29 | uniform, slope fixed at 1/3 | yes | shell plus external cloud at fixed distance | published GeV–TeV spectra | 3 | full text (read 2026-10-16, [chen2026.md](chen2026.md)) |
| 5 | **Telezhinsky, Dwarkadas & Pohl 2012**, A&A 541, A153, arXiv:1112.3194 | test-particle transport plus SNR hydro; spectra at a cloud or dense shell at 12 and 16 pc | **yes, in r**: D1 Bohm inside and upstream, Galactic beyond a transition radius; D2 smoother | yes, from the acceleration history | MC or dense shell, two distances, Type Ia and Ic | none (generic) | **3** (solver class and geometry; no measurement) | full text (abstract, §2–3 D models, §4 results headers) |
| 6 | **Brose+2020**, A&A 634, A59, arXiv:1909.08484 | RATPaC: CR + turbulence + hydro to 100 kyr; breaks at 10–100 GeV from escape; spectra like W44 and IC 443 | **yes, D(r, t, p) self-consistent** | yes | uniform ambient, illuminated clouds in §5 | none (generic; compared qualitatively with W44, IC 443) | 2 | full text (abstract, §3, §5, grep) |
| 7 | **Brose, Pohl & Sushch 2021**, A&A, arXiv:2108.10773 | RATPaC halos and morphology to 25 kyr; projected profiles at 100 GeV and 3 TeV | yes, self-consistent | yes | spherical, uniform | none | **2–3** (energy-dependent profiles; hadronic halo "unlikely detectable") | full text (abstract, §3, Fig. 2 discussion) |
| 8 | **Bao, Blasi & Chen 2024**, ApJ, arXiv:2405.08385 | cocoons of suppressed D around SNRs; HB9 and W28 clouds; phenomenological constant-D (1D, 3D) and self-generated D(z, t) | constant (phenomenological) or self-generated | release at E_max(t) or impulsive | clouds at fixed distances | HB9, W28 cloud spectra | **2–3** (clouds at known distances, W28) | full text (abstract, §1, §3, §4) |
| 9 | **Li & Chen 2012**, MNRAS, arXiv:1108.4541 | accumulative diffusion, finite cloud thickness; 9 interacting SNRs; δ_D = 0.5–0.7, D ≈ 10⁻²D_Gal | uniform | continuous injection (accumulated) | cloud shell, thickness ΔR varied | 9 SNRs, GeV+TeV | **3** (slope above break → δ_D, thin vs thick) | full text (abstract, §2, §3 headers) |
| 10 | **Li, Liu & Giacinti 2024**, A&A 689, A257, arXiv:2408.09141 | G150.3+4.5; burst point source; low-energy break at 4D(E_b)T ≃ r_s; N ∝ E^−(Γ+3δ_D/2) above; δ_D = 1 | uniform | burst at t = 0 | cloud at r_s ≈ R = 21 pc | Fermi, 14 yr | **2** (different feature, see Q2) | full text (§4 formula, eq. 3 and text) |
| 11 | **Li+2025**, arXiv:2510.01340 | G172.8+1.5, same formula; zones A, B with D ≈ 1.5×10²⁶ and 4.8×10²⁴ | uniform per zone | burst | two zones of gas | Fermi | 2 | full text (§4.1 formula) |
| 12 | **Tang 2019**, MNRAS 482, 3843, arXiv:1707.00958 | 10 interacting SNRs: the Ohira-type escape scenario predicts more spectral diversity than seen; questions the free-escape boundary | uniform | yes | spatial SNR/MC configurations (L1, t) | 10 SNRs, GeV+TeV | **2–3** (population test of the escape model) | full text (abstract, §3, §5 discussion) |
| 13 | **Zhang & Chen 2016**, ApJ 821, 43, arXiv:1510.01893 | two-zone *emission* model of RX J1713.7: inside (trapped) plus outside (escaped protons) | uniform D outside | accumulative | clumpy cavity plus outer dense gas | RX J1713.7, MCMC | 2 | full text (abstract, §2 start) |
| 14 | **Gabici, Casanova, Aharonian & Rowell 2010**, SF2A, arXiv:1009.5291 | W28: point source, isotropic uniform D; three clouds at 12, 20, 20 pc; χ and δ_D correlated | uniform | impulsive | three clouds, fixed projected distances | H.E.S.S., Fermi | 3 (Q4: clouds at known distances; degeneracy stated) | full text (4 pp) |
| 15 | **MAGIC+Fermi W44, 2025**, A&A 693, A255, arXiv:2501.03889 | Celli-type escape fit; D_ext = χD_Gal, χ = 0.2, δ_C = 2, p_M = 100 TeV; adds a "broken-shock" scenario | uniform | yes | two clouds NW and SE | Fermi+MAGIC | 3 (same method as 3/4, one source) | full text (§4.1–4.2) |
| 16 | **Huang+2025 (G335.2+0.1)**, arXiv:2507.08709 | clouds illuminated by particles diffusing inside an expanding bubble; reports δ_D = 0.6, D ~ 10× below Galactic | uniform inside the bubble | accumulative | bubble cavity and wall | Fermi | 2 | abstract (text greps only) |
| 17 | **Li+2026 (G21.8−3.0)**, arXiv:2611.23744 | D suppressed by several tens in a wind cavity | uniform | burst | cloud outside the cavity | Fermi | 2 | abstract |
| 18 | **LHAASO IC 443, 2025/26**, arXiv:2510.26112 | C0 (point-like) and C1 (extended) split; BPL proton break 0.38 TeV, ≥300 TeV cutoff; break read as loss of confinement ("less effectively confined and diffuse out") | n/a | n/a | n/a | data | 1–2 (reading of the break = E_max; Q2) | full text (§Discussion) |
| 19 | **Xian+2026 (IC 443 C0, C1)**, arXiv:2611.24300 | C0: SNR–MC hadronic model with finite source size; C1: *spatially dependent multi-zone leptonic* transport, D1 = 10²⁶ (≈ 100× below ISM) | multi-zone, electrons | PWN-like injection | zones | LHAASO IC 443 | 2 (spatial D, but leptons) | abstract (greps of §2) |
| 20 | **Shen, Zeng & Yuan 2026**, arXiv:2608.18481 | time-dependent one-zone proton evolution; reproduces E_br(t) and α(t) trends; source spectrum for Galactic CR | no (one zone) | E_max(t) with δ_C = 3.5 | none | the Zeng+ sample of breaks | **2** (Q6) | abstract plus section scan |
| 21 | **Suzuki+2022**, ApJ 924, 45, arXiv:2110.13304; proceedings 2310.19616 | E_br, E_cut vs age for 38 SNRs | none | none | none | 38 SNRs | 2 | full text (earlier, [suzuki2022.md](suzuki2022.md)); proceedings abstract |
| 22 | **Zeng, Xin & Liu 2019**, arXiv:1811.12644 | 35 SNRs, one-zone; E_br falls with age | none | none | none | 35 SNRs | 2 | abstract (earlier) |
| 23 | **Nava+2016** arXiv:1606.06902; **Nava+2019** arXiv:1903.03193; Brahimi+ (Nava II/III) arXiv:1909.04530 | self-generated, non-linear D around escaping CRs, neutrals and ionised phases; D suppressed 5–10× for about the escape time | **yes, D(r, t, p) from the CR gradient** | a source of CRs with prescribed escape | uniform ISM phases | none | 2 | abstract (1606.06902 text scanned) |
| 24 | **Malkov, Diamond, Sagdeev & Aharonian 2013**, arXiv:1207.4728 | analytic self-similar self-regulated escape | yes (self-similar) | burst | none | none | 1–2 | abstract |
| 25 | **Fujita, Ohira & Yamazaki 2010**, arXiv:1002.4871 "Slow diffusion of CRs around an SNR" | streaming-generated Alfvén waves slow diffusion around the SNR | yes (slow zone) | yes | uniform | none | 2 | abstract only (search snippet; PDF downloaded, not read) |
| 26 | **Jacobs, Mertsch & Phan 2021**, arXiv:2112.09708 | self-confinement of ≲ 10 GeV CRs around SNRs, with losses | yes | yes | warm ISM phases | none | 1–2 | abstract |
| 27 | **Mitchell & Celli 2024**, arXiv:2410.13484 | UHE illumination of clouds around known SNRs with physical escape | uniform | yes | clouds | LHAASO catalogue | 2 | abstract |
| 28 | **Blasi 2025 (Cas A)**, arXiv:2509.08447 | LHAASO non-detection constrains escape; stresses near-source propagation | self-generated | yes | none | LHAASO region | 1–2 | abstract |
| 29 | **Liu, Bao & Liu 2026**, arXiv:2606.19701 | exact Green's function for *two-zone* diffusion (slow inner region), applied to the local CR spectrum | two-zone, step | burst or continuous | none | AMS-02 etc. | 1–2 (useful analytic benchmark for the two-zone solver) | abstract |
| 30 | **Feijen+2025**, arXiv:2507.17622 | Gammapy tool for quantifying energy-dependent morphology | n/a | n/a | n/a | n/a | 1 (analysis tool for Q5) | abstract |
| 31 | **MAGIC γ Cygni 2020**, arXiv:2010.15854 | GeV vs TeV morphology of γ Cygni; evidence for CR escape | n/a | n/a | n/a | MAGIC+Fermi | 2 (Q5, observation) | abstract |
| 32 | **Oka & Ishizaki 2023**, PoS(ICRC2023) 830 | HB9 "delayed" γ-rays at clouds | uniform | yes | clouds | Fermi 12 yr | 1–2 | abstract (PoS page) |
| 33 | **Einecke+2023**, PoS(ICRC2023) 923 | W28 γ-ray *morphology* modelling in 3D | — | — | 3D gas | W28 | 2 (Q5) | abstract (PoS page) |
| 34 | Morlino & Celli 2021 (escape and the CR electron spectrum), cited in 2609.35093 | not read | — | — | — | — | 1 | unverified (seen only as a citation) |
| 35 | Other titles in the Celli+2019 and Brose+2020 citation lists (e.g. 2604.22621, 2607.29488, 2602.07610, 2611.14107, 2012.12073, 2108.11688, 2603.28701) | not close by title or abstract (2607.29488 and 2602.07610 PDFs downloaded, only abstracts read) | — | — | — | — | 0–1 | abstract / unverified |

Codes: see Q7.

## Answers

### Q1. Spatially dependent or two-zone D around SNRs with escape
- **Closest:** Telezhinsky+2012 (two prescribed zones D1/D2, hydro-driven escape, cloud or shell at two distances; generic, no data), RATPaC (Brose+2020/2021, self-consistent D(r, t, p)), Bao+2024 (self-generated D(z, t) plus constant-D comparison, HB9 and W28).
- **Fit to real SNRs:** all fits that I found (Celli & Morlino 2026, Chen+2026, MAGIC W44 2025, Li & Chen 2012, Li+ 2024/25) use *one uniform* D for the escaped particles (inside and outside). Spatial dependence is generic or self-generated, not fitted. The one multi-zone fit is leptonic (Xian+2026, IC 443 C1).
- Escape is tied to E_max(t) in Celli-type papers (3, 4, 15), in RATPaC, and in Bao+2024 (optionally). Li+ (10, 11) use a burst at t = 0.
- None predicts the *position* of E_dil relative to E_max. Ohira+2011 give the ingredients (R_d vs R_esc) and place p_br,ext/p_br,2 relative to p_br,1 for four SNRs.

### Q2. Two readings of the break
- **Confinement limit (E_max):** Celli+2019 and descendants; LHAASO IC 443 says its 0.38 TeV break is "possibly due to… less effectively confined"; MAGIC W44.
- **Dilution scale:** Li+2024/2025 (full text read). The formula N_p(E, r_s, T) ∝ Q(E) (4πD(E)T)^−3/2 exp(−r_s²/4DT) is the burst solution; the "break" E_b where 4D(E_b)T ≃ r_s is the *low-energy cut-off* of what reaches a cloud at r_s; above E_b N ∝ E^−(Γ+3δ_D/2). So in Li+ the dilution scale marks a rise-and-fall, with the cloud at r_s ≈ R. It is not the same feature as the SNR's own steepening. **Their δ_D = 1 was chosen to match a soft GeV spectrum (G150.3).** They do not compare it with an E_max reading.
- **Both, with a second feature between them:** **Ohira+2011** (p_br,1 versus p_br,ext and p_br,2; "for W51C and IC 443, the model predicts second breaks seen around 30 GeV and 15 GeV"; the paper does not say whether these are proton or γ-ray energies in the passage I read). Tang 2019 tests this scenario statistically and finds a mismatch in diversity.
- **Tested against each other with Fermi+TeV data for IC 443 or others:** not found. The closest data-side statement is the LHAASO/H.E.S.S. IC 443 break (168 GeV proton break in H.E.S.S., 0.38 TeV BPL in LHAASO), read as confinement loss only.

### Q3. Using the slope above the break for δ_D
- **Li & Chen 2012** use the slope above the break (α₂ ≈ p + δ_D for continuous injection) with the cloud thickness ΔR as a parameter and find δ_D = 0.5–0.7; they note that a thicker cloud makes the slope change gentler. They fit p and δ_D jointly (the degeneracy exists but is not discussed in the parts I read).
- **Ohira+2011**: 1.5δ vs 0.5δ steps (R_d⁻³ vs R_d⁻¹), plus the escape-history exponent β/α. That is the "3δ/2 vs δ/2" structure of the thin-gas regime, the same one T-001 found (thin vs filled).
- **Li+2024/25** use 3δ_D/2 above E_b; **Celli+2019** use the slope above the break to constrain δ_C and χ.
- **Gabici+2010** (W28): χ and δ_D are strongly correlated. They state this and plot the allowed region.
- **Tang 2019** (full text): the escaped-CR scenario predicts more diversity of spectral shapes than seen in 10 SNRs. The conclusion is aimed at the free-escape boundary, so it is a test the E_dil map has to pass.
- Nobody found accounts for all three: escape-history term, δ–D degeneracy and thin-vs-filled in one fit.

### Q4. Clouds at known distances
- W28: Gabici+2010 (three clouds, point source, uniform D, δ_D–χ correlation); Li & Chen 2012; Bao+2024; Chen+2026 (regions A and B at 31 and 46 pc, fixed). HB9: Bao+2024 and Oka & Ishizaki 2023. W44: MAGIC 2025 (NW and SE clouds).
- None uses a *moving shell* with spatially varying D to get r_d(E) per cloud. Bao+2024 do release at E_max(t) in an optional variant.
- Einecke+2023 (ICRC) is modelling W28 morphology in 3D (abstract only).

### Q5. Energy-dependent morphology
- **Theory:** Brose+2021 (generic radial profiles at 100 GeV and 3 TeV, halos of electrons; the hadronic halo is faint). Bao+2024 (TeV-halo-style cocoon applied to SNRs, concluding "no solid evidence" from HB9/W28). Xian+2026 (a multi-zone model for IC 443 C1, leptonic).
- **Data:** γ Cygni (MAGIC 2020), IC 443 C0/C1 (LHAASO), W44 (LHAASO ICRC 2025 abstract), W51 and Puppis A (Fermi). None converts size(E) into D(E) with an escape-history model.
- Tool: Feijen+2025 (Gammapy) measures energy dependence of morphology.

### Q6. Population studies
- Observed trend: Zeng+2019 and Suzuki+2022 (E_br ∝ t^−0.77±0.23). Model of the trend: **Shen+2026** (one zone; time-dependent E_max, δ_C = 3.5). Population test of the escape model: Tang 2019 (10 SNRs). Chen+2026 (4 SNRs).
- **E_max(t) vs E_dil(t) separated in a population: not found.**

### Q7. Codes

| Code | Public? | Spatial D? | Time-dependent? | SNR source term? | Effort to adapt |
|---|---|---|---|---|---|
| **SAETASS** (JCAP 2026(09) 133, arXiv 2604.18703; github.com/saetass/saetass, clone of jmgarciamorillo/SAETASS; v0.6.2, 2026-11-24; BSD-3) | yes, open source, on PyPI, active | **yes, D(t, r, p)** as an array or a callable of t, including p-dependent D; harmonic-mean face fluxes, so a step in D is handled | yes | generic Q(r, p, t) callable; advection and adiabatic losses (DSA) available; **γ-ray module now exists** (π⁰ decay with AAfrag, neutrinos, IC, synchrotron), but only for a *static* n_gas(r) and as a volume-integrated flux (no projection) | **small**: 435 of its tests pass here; my checks in [results/T-002_saetass_check](../results/T-002_saetass_check/) reproduce the analytic shell solution to 0.3% and a reference solver to 1e-7. To do on our side: regularised release pulses, time-dependent n(r, t), projection. See the SAETASS section below |
| RATPaC (Telezhinsky, Brose, Pohl, Sushch) | **no** (SAETASS paper: "not publicly available or open source") | yes, self-consistent | yes | full | collaboration only; ask for benchmark runs via the supervisor |
| CRIPTIC (Krumholz+2022) | public; docs at criptic.readthedocs.io; hosting not verified (the Bitbucket claim from the task is unverified) | yes: user-defined Propagation class returns κ_∥, κ_⊥, κ_pp per position | yes | arbitrary sources | medium (C++ SDE/packet code; noisy at low occupancy) |
| CRPropa 3.2 (DiffusionSDE) and the generalised SDE solver (arXiv 2410.01472) | public | stock solver assumes constant eigenvalues; the 2024 solver is for arbitrary turbulence/diffusion tensors | yes | arbitrary | medium to large; not fit for a 1D radial problem |
| GALPROP v57 (arXiv 2112.12745), DRAGON2 | public | DRAGON2 abstract/search: position- and energy-dependent coefficients; GALPROP likewise | time-dependent options | Galactic-scale | large and wrong geometry for a 20 pc problem |

SAETASS: the arXiv text was partly read and the repository (v0.6.2, commit 13103016) was cloned, its tests run and three own checks written (see the SAETASS section). Its published application is a wind-blown-bubble benchmark, not an SNR with escape.

## SAETASS check (2026-12-01, follow-up to open question 1)

Repository cloned to `data/raw/T-002_saetass/src` (DS-015, commit 13103016, 2026-11-24, v0.6.2). Installed from that clone into an isolated Python 3.13 venv (scratchpad). Its own suite: **435 passed** (48 s; tutorials and emission tests excluded). Own checks, scripts in `scripts/T-002_saetass_check/`, outputs in `results/T-002_saetass_check/`:

| Check | Setup | Result |
|---|---|---|
| A: uniform D(p), thin shell at R = 10 pc released at t = 0 | 799 radial cells, 9 momentum bins, t = 20 kyr, r_d/R = 0.5–1.6 | N conserved to 1e-4; fraction inside R within 0.001 of the analytic shell Green function (Ohira+2011 Eq. 6) in every bin; max profile deviation 0.3% of peak (finite shell width) |
| B: two-zone D (r < 30 pc suppressed, ×10 outside) | same grid, t = 50 kyr | matches an independent BDF integration of the same finite-volume system to 1e-7 (same discretisation, so this tests the time stepping and the face treatment, not the scheme) |
| C: energy-dependent release time t_esc(p) via a source callable Q(r, p, t), 2 kyr pulse | t = 60 kyr | f_inside agrees with the analytic solution for each p's own elapsed time to < 0.001, **but** N_tot is 1.025 in the bin whose release pulse starts exactly on a step boundary (one extra step of source). Release pulses must be regularised or aligned with the time grid |
| D: time-dependent halo D(t) via a callable | 1600 steps, 9×799 cells | matches the reference to 4 digits; 0.2 s wall time |

What it gives us: 1D spherical grid with non-uniform radial spacing; D(t, r, p) arbitrary; free outer boundary (Dirichlet, Neumann or outflow); particle conservation; speed (a full (r, p, t) run takes seconds); active maintenance and a citable paper (JCAP 2026, 09, 133).

What we would still have to build:
- the escape source (delta shell at R(t_esc(p)) with a conserved total, Celli normalisation);
- the confined population inside the SNR (analytic, Celli+2019), added to the escaped one;
- the time-dependent gas profile n(r, t) inside the remnant. The emission module takes a *static* n_gas(r) and returns a volume-integrated flux (no line-of-sight projection), so radial GeV vs TeV profiles need our own projection and a per-time gas profile;
- a moving-shell source on a fixed grid needs radial refinement near the shell. Alternatively release from a fixed grid cell per energy, as test C does;
- confidence in conservation near the pulses (caveat of test C).
Not checked: parallel sweeps, the advection operator with a moving shock, memory use on large grids, the emission module numerics, and the licence terms of the AAfrag cross-section tables it pulls in.

## Open questions for the user

1. *(answered 2026-12-01)* SAETASS was checked: see the section above. Decision for the user: adopt it as the solver core, or still build our own?
2. *(answered 2026-12-01)* Ohira+2011: the second breaks (~30 GeV for W51C, ~15 GeV for IC 443) are quoted in photon energy from Figs. 1 and 4; the proton momenta are p_br,2 = 124 and p_br,ext = 151 GeV/c. Details in [ohira2011.md](ohira2011.md).
3. Do you want me to ask the supervisor about Li, Liu & Giacinti's reading of the break and about Ohira+2011, since his note and the draft put dilution at E_max?
4. Should the remaining unread items (Aharonian & Atoyan 1996, Gabici+2009, Fujita+2009/2010, Li & Chen 2010, Ohira+2010) be read in full before any novelty claim goes into the paper?
