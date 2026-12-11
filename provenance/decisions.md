# Decision register

Status values: `OPEN` → `PROPOSED` → `ACCEPTED` / `REJECTED` / `SUPERSEDED by D-xxx`. See [README.md](README.md) for the conventions.

## Summary

| ID | Date | Topic | Status | Decided by | Source |
|---|---|---|---|---|---|
| D-001 | 2026-10-15 | Project scope: $D(E)$ from γ-ray breaks of hadronic SNRs; first step is a census of 4FGL counterparts | ACCEPTED | user | P-0001 |
| D-002 | 2026-10-15 | SED modelling tool: naima | ACCEPTED | user | P-0001 |
| D-003 | 2026-10-15 | Fermi catalogue: FL16Y `gll_psc_v41.fit` (replaces the 4FGL-DR4 proposal) | ACCEPTED | user (supplied the file) | P-0001, P-0013 |
| D-004 | 2026-10-15 | SNR catalogues: Green 2024 as master; Zhou+2023, SNRcat and Jiang+2010 as supplements; candidates excluded | ACCEPTED (Green part); supplements still proposed | user | P-0001, P-0013 |
| D-005 | 2026-10-15 | Provenance system, including automatic verbatim prompt logging | ACCEPTED (implemented; user may veto) | user (asked for it); Claude (implementation) | P-0001 |
| D-006 | 2026-10-15 | Physical mapping from $E_{\rm br}$ to $D$ | OPEN | — | P-0001 |
| D-007 | 2026-10-15 | Hadronic selection policy | OPEN (implemented as proposed rules in D-025, pending acceptance) | — | P-0001 |
| D-008 | 2026-10-15 | Novelty framing with respect to Suzuki+2022 and Zeng+2019 | OPEN | — | P-0001 |
| D-009 | 2026-10-15 | Age scope | OPEN (proposal: all ages, < 3–4 kyr flagged as priority) | — | P-0001 |
| D-010 | 2026-10-15 | Put the project under git | ACCEPTED (initialised 2026-10-16; FITS and PDF files git-ignored) | user | P-0013 |
| D-011 | 2026-10-15 | Python environment: the existing conda env `naima` (Python 3.12.9, astropy 7.0.1, naima 0.10.2) | ACCEPTED | user | P-0013 |
| D-012 | 2026-10-15 | Validate the catalogue-SED method on W44 and IC 443 before applying it to unpublished SNRs | DONE 2026-12-10 (result: go for E_p,br ≲ 50 GeV; TeV needed above ~100 GeV); see results/validation_catalogue_sed | Claude (proposed) | P-0001 |
| D-013 | 2026-10-16 | Re-scope Step 1: start from the existing $E_{\rm br}$ sample plus environment data, not a γ-ray re-analysis of the whole catalogue | PROPOSED | user + Claude (proposed); needs the supervisor | P-0010 |
| D-014 | 2026-10-16 | Cross-match rules (radius, margin, classes kept) plus Claude's implementation choices (tiers, clean definition, serious flag bits) | ACCEPTED (rules); PROPOSED (implementation details) | user (rules); Claude (details) | P-0011, P-0013 |
| D-015 | 2026-11-28 | T-001 E_dil estimate: working assumptions (table E_br read as proton E_max; derived E_max with D_sh,0 = 10^25.8; τ = t; coverage classes; f_inside check at m = 0.4 for IC 443) | PROPOSED | Claude (proposed) | T-001 (no P-ID) |
| D-017 | 2026-12-10 | Start an interpretation-independent measurement layer now: proton-space shape fits (E_p,br, Δs, smoothness, upper cutoff) for a hadronically tiered sample; scenario-dependent modelling and D conversion wait for D-006 | PROPOSED | Claude (proposed); needs user + supervisor | no P-ID (hook not logging) |
| D-018 | 2026-12-10 | D-012 validation settings: FL16Y 8 bands, band-integrated π⁰ model (Kafexhiu kernel), SBPL in total proton energy (w = 0.1 main, 0.5 and E > 300 MeV variants), one-sided ULs, D-016 SysRel, flat priors, emcee 32×4000 | PROPOSED | Claude (proposed) | no P-ID |
| D-019 | 2026-12-11 | Joint FL16Y + TeV fits: TeV power law → normalisation at E0 (+20% cross-cal) + index over its range; 'shape' variant without TeV normalisations; free A; W 28 H.E.S.S. points (unverified) as sensitivity only; W 51C LHAASO and the neighbouring FL16Y J1922.8+1413 not included | PROPOSED | Claude (proposed) | no P-ID |
| D-020 | 2026-12-11 | Screening run and hadronic tiers: sample = Suzuki+2022 ∪ DS-007 ∪ census clean+curved ∪ evidence table (55); status classes (measured / needs TeV / no break / faint); tiers H1/H2/H3/C/L/Y/U with evidence source and a verify flag; ages from Suzuki+2022 t_b, else DS-007 | PROPOSED | Claude (proposed); tiers need user + supervisor review | no P-ID |
| D-021 | 2026-12-11 | Injection-recovery test for no-break/faint remnants: W44-like (Δs 1.5) and IC443-like (Δs 0.8) templates below the observed slope; 100 realisations × 11 E_b; classes excluded (IC443-like ≥ 90% over contiguous ≥ 0.5 dex) / strong break excluded / weakly limited / undetectable / break hinted | PROPOSED | Claude (proposed) | no P-ID |
| D-022 | 2026-12-11 | Step A TeV joint fits: IC 443 TeV set v2 (MAGIC, VERITAS, LHAASO C0, HAWC PS); new W 49B, G349.7+0.2, CTB 37A (HESS dedicated), G359.1−0.5 and W 41 (HGPS); approximate E_max for index ranges; a TeV fit counts as measured only if χ²/ndof < 3 and the 95% range < 1.3 dex below 1 TeV | PROPOSED | Claude (proposed) | no P-ID |
| D-023 | 2026-12-11 | Step B: fit published flux points where tabulated (IC 443 LHAASO 2025 Tables S2/S3); 5% sys floor on Fermi points; UL one-sided with σ = UL/2; stop digitising older (≤ 2019, ≤ 10 yr) papers, superseded by D-024 | PROPOSED | Claude (proposed) | no P-ID |
| D-024 | 2026-12-11 | Own 16-yr Fermi-LAT SEDs on the user's AlmaLinux machine via a handoff brief (handoff/FERMI_LAT_16YR_SED_HANDOFF.md): 55 targets, SOURCE FB 100 MeV–1 TeV, 5 SED bins/decade, PSF3 50–100 MeV, ±6% diffuse systematics, validation on IC 443 (LHAASO S3) and W 44 first | PROPOSED (the user asked for the handoff) | user (asked) + Claude (recipe) | no P-ID |
| D-025 | 2026-12-11 | Hadronic tiers rebuilt by explicit rules from Jiang+2010 Table 2 and Zhou+2023 Table 3 (scripts/hadronic_tiers.py): strong = maser or line broadening or (morphological match + shock tracer); H1 = strong + detected pion bump (4 papers checked); C = confusion by PSR/PWN overlap, Jiang composite type or GC; new tier N; Y = < 3 kyr without strong contact. Supersedes the memory-based evidence in D-020 | PROPOSED | Claude (proposed); needs user + supervisor review | no P-ID |
| D-026 | 2026-12-11 | Collapse the 7 tiers into 3 action classes: hadronic (H1+H2; pion bump kept as a flag), uncertain (H3+C; each with the one check that could promote it), excluded (L+N+Y). Detailed tier kept as tier_detail | PROPOSED (the user asked for fewer tiers) | user (asked) + Claude (grouping) | no P-ID |
| D-027 | 2026-12-11 | PSR/PWN confusion refined: ignore MSPs and pulsars outside Green radius + 0.1 deg; a remnant whose own FL16Y source is classed PSR goes to 'uncertain' (fix: off-pulse analysis, added to the handoff). HB 21, RCW 103, 4C−04.71 → hadronic; CTB 37A, G348.5−0.0, G5.4−1.2 → uncertain (their GeV 'break' is a pulsar cutoff) | PROPOSED | Claude (proposed), after the user asked to check the overlaps | no P-ID |

---

## Details

### D-001: Project scope
- **Context.** The supervisor presented a literature compilation of $E_{\rm br}$ (γ-ray SED) versus SNR age, mostly for SNRs ≳ 3–4 kyr plus Cas A. The idea is to constrain the CR diffusion coefficient from breaks in hadronic SNRs.
- **Decision.** Pursue it. The first step is to find how many Galactic SNRs can be recovered from the latest Fermi-LAT catalogue, then select the hadronic ones, then model them in naima.
- **See also.** [rationale.md](../rationale.md)

### D-002: naima for SED modelling
- **Decision.** Use naima (`PionDecay` with the Kafexhiu et al. 2014 parametrisation; MCMC through emcee).
- **Open sub-choices** (to settle in Stage 3): the proton spectral shapes (BPL / ECPL / ECBPL), the high-energy hadronic model (`hiEmodel`), the nuclear enhancement factor, and the leptonic comparison model.

### D-003: 4FGL-DR4 as the Fermi catalogue
- **Context.** Searches on 2026-10-15 found DR4 (14 yr, 7194 sources; arXiv:2307.12546) as the latest release, and no DR5.
- **Proposal.** Use DR4, record its exact FITS version and sha256 in the data registry, and switch to a newer release if one appears during the project.
- **Waiting for.** The user to supply the file, or to approve downloading it from the FSSC.
- **Update 2026-10-16 (P-0003).** A newer list exists: the **Fermi-LAT 16-year Source List, FL16Y** (Ballet, Bruel, Burnett & Lott 2026, arXiv:2602.22148; v4 dated 29 Apr 2026; 7220 sources; 16 yr to Aug 2024; files at fermi.gsfc.nasa.gov/ssc/data/access/lat/fl16y/). It was found through Chen+2026 ref. [67]; the 2026-10-15 search had missed it.
  - **Revised proposal:** use FL16Y if its FITS file has the same spectral and band-flux columns as 4FGL. Otherwise use 4FGL-DR4 for its documented columns and cross-check against FL16Y.
  - Check the FL16Y release notes for caveats (it is an "early" list).

### D-004: SNR catalogues
- **Options considered:**
  - Green 2024 (310 SNRs; the standard radio-based list)
  - SNRcat (U. Manitoba; high-energy-oriented, with ages and distances; maintenance status unclear)
  - Zhou+2023 ApJS (systematic SNR–molecular-cloud associations; machine-readable; probably limited to the northern-plane footprint of the MWISP CO survey)
  - Jiang+2010 (list of SNRs interacting with clouds, all-sky)
  - catalogues of candidate SNRs
- **Proposal.**
  - Green 2024 is the master list; it has the cleanest definition of "SNR".
  - The others are attribute sources: molecular-cloud interaction from Zhou+2023 and Jiang+2010; age and distance from SNRcat and the literature.
  - Exclude candidates in the first pass.
- **Waiting for.** User or supervisor confirmation.

### D-005: Provenance system
- **Decision.** Create `provenance/` with a prompt log, a timeline, a decision register and a data registry. Prompts are logged verbatim by a `UserPromptSubmit` hook (`.claude/hooks/log_prompt.py`) so the record does not depend on anyone remembering to write it. P-0001 was backfilled by hand because the hook was installed while that prompt was being answered.
- **User can veto.** Disable the hook through `/hooks`, or delete it from `.claude/settings.json`.

### D-006: Mapping from $E_{\rm br}$ to $D$ (OPEN)
- **Options:**
  - (a) escape or confinement: $D(E_{\rm br}) \approx \xi R^2/t$, where $\xi$ depends on geometry and on which length is used (precursor, $R_{\rm sh}$ or SNR–cloud distance)
  - (b) ion–neutral damping (Malkov+2011): $E_{\rm br}$ is set by $B$, ionisation and $n_n$, with $\Delta s = 1$
  - (c) for young SNRs, an acceleration-limited cutoff
- **Why it matters now.** It decides which extra quantities the census must collect.
- **Default until decided.** Collect $R$, $t$, $n$, $u_{\rm sh}$, the SNR–cloud distance and any ionisation or $B$ estimates.
- **Question for the supervisor.** Which mechanism underlies the preliminary plot?
- **Update 2026-10-26 (P-0016).** The supervisor's table (DS-007) reproduces, to within rounding, with $D_{\rm br}=u_{\rm sh}^2 t/[8(1-m)]$, $u_{\rm sh}=mR/t$: acceleration time $8D/u_{\rm sh}^2$ equal to the deceleration time $t/(1-m)$. This was reverse-engineered by Claude and is **not yet confirmed** by the supervisor.
  - It is a fourth option, **(d) deceleration-limited acceleration at the shock**. It gives $D$ *at the shock*, not in the surrounding medium, and does not use the γ-ray data except to assign the energy $E_{\rm br}$.
  - Proposal (Claude): compute $D$ under (a) precursor escape, (a′) leakage $R^2/4t$ and (d) side by side, and carry $m$ as a systematic (0.78 dex between $m$ = 0.25 and 0.5). Details: [results/supervisor_table/notes.md](../results/supervisor_table/notes.md).

### D-007: Hadronic selection (OPEN)
- **Proposal.** Primary criterion: documented SNR–cloud interaction (OH 1720 MHz masers, broadened CO lines, NIR H₂, a γ-ray/CO spatial match). Secondary criterion: spectral shape (significant curvature, soft index above the peak). Two tiers, *confirmed* and *probable*. Exclude, or list separately, sources confused with a PSR or PWN.

### D-008: Novelty framing (OPEN, needs the supervisor)
- **Context.** Suzuki+2022 already measured $E_{\rm br}\propto t^{-0.77\pm0.23}$ for 38 SNRs. The paper was read in full on 2026-10-16 (P-0002); see [literature/suzuki2022.md](../literature/suzuki2022.md).
  - They interpret the break as the maximum energy of accelerated particles and **do not derive $D$**.
  - They **assume** all 38 are hadronic.
  - They fit in γ-ray space.
  - They **failed to explain the 1–1.6 dex scatter** with X-ray $n_e$ or shock speed.
- **Revised proposal (2026-10-16).** Re-measuring $E_{\rm br}(t)$ alone is incremental and should not be the selling point. The novelty should be:
  1. explaining the scatter in $E_{\rm br}$ at fixed age through the environment (density of the illuminated molecular gas, ionisation, SNR–cloud geometry);
  2. converting each break into $D(E)$, with propagated age and distance uncertainties;
  3. a clean hadronic sample fitted in proton space with naima;
  4. DR4, and SNRs outside the Acero+2016 and Zeng+2019 lists.
- **Consequence for Stage 1.** The census must collect environmental parameters (CO-based cloud density and distance), not only γ-ray properties.
- **To do before deciding.** Ask the supervisor whether their plot comes from Suzuki+2022, and agree on the framing.
- **Not an overlap.** Chen et al. 2026 (arXiv:2608.18954) models 4 SNRs in detail.
- **Update 2026-10-26 (P-0017), Claude (proposed).** Li & Chen 2012 already infer $D\sim10^{-2}D_{\rm Gal}$ from the breaks of 9 interacting SNRs, so "per-source $D$" alone is weak. The proposed novelty, in order:
  1. Test break mechanisms against the CO/HI environment: $E_{\rm br}$ (or $D_{\rm br}$) versus $n_p$, using Sano-group and Zhou+2023 densities.
  2. Fit $\delta$ and $D_0$ from the population rather than assuming them.
  3. Carry the systematics of the choice of mapping and of $m$.
  4. Link to the age–$W_p$ relation, which uses the same gas.
  Needs an ADS citation check before it is adopted.

### D-009: Age scope (OPEN)
- **Proposal.** Include all ages and flag < 3–4 kyr as the priority gap. Note that in young SNRs the feature is usually an acceleration cutoff, not a transport break.

### D-010: git (OPEN)
- **Proposal.** Run `git init`, with a `.gitignore` for large data files. This complements the provenance logs with exact, timestamped file history. Waiting for user approval.

### D-011: Python environment and compute (OPEN)
- **Proposal.** A dedicated conda environment `snrdiff` for Stages 1–3. fermitools and fermipy are needed only from Stage 4; ask where those analyses should run (laptop or cluster).

### D-012: Validate the catalogue SED first (PROPOSED)
- **Proposal.** Fit 4FGL band fluxes alone for W44 and IC 443 (and W51C and W28 if feasible) and compare $E_{p,\rm br}$ with the dedicated analyses.
- **Go / no-go.** If they agree, use the catalogue route for the bright unpublished candidates. Otherwise, run dedicated fermipy analyses.

### D-013: Re-scope Step 1 (PROPOSED, needs the supervisor)
- **Context (user, P-0010).** Re-fitting catalogue SEDs for every SNR adds little:
  - the bright sources are already in Suzuki+2022 (38 SNRs with published spectra);
  - the remaining sources are faint and would need costly dedicated analyses.
- **Agreed.** New $E_{\rm br}$ measurements should not be the product.
- **Proposal.** Step 1 becomes a cheap test of whether the *science* claim holds, using existing breaks:
  1. Take the Suzuki+2022 Table 3 values of $E_{\rm br}$ (and $E_{\rm cut}$), plus the published values in the supervisor's compilation.
  2. Classify each SNR as hadronic or not using environmental evidence (Zhou+2023, Jiang+2010, OH masers).
  3. Collect the density, mass and distance of the illuminated cloud from CO, plus ages and radii (Suzuki Table 2 is a starting point).
  4. Compute $D(E_{p,\rm br}) \approx \xi R^2/t$ with propagated age and distance uncertainties, and test whether the scatter at fixed age correlates with the environment.
- **The catalogue census becomes optional.** A cheap cross-match against FL16Y would only check whether any *bright* SNR missing from Suzuki's lists now has a well-measured curved spectrum. No dedicated analyses of faint sources.
- **Risk.** After hadronic selection, and with $E_{\rm br}$ undetermined for 8 of Suzuki's objects, the sample may shrink to about 15–20 sources. That may be too few to detect a correlation with the environment. The test itself would show this within a week or two, before any larger investment.

### D-014: Green × Fermi cross-match rules
- **Accepted by the user (P-0013):**
  - match if $\text{sep} \le R_{\rm SNR} + r_{95} + 0.1^\circ$, with any overlap counting for extended Fermi sources;
  - keep all Fermi classes and flag pulsars and PWNe;
  - exclude SNR candidates.
- **Implementation details chosen by Claude (PROPOSED):**
  - $R_{\rm SNR}$ is Green's semi-major axis, with the ellipse treated as a circle because Green gives no position angle.
  - Evidence tiers A–F, as defined in [results/census/first_pass_report.md](../results/census/first_pass_report.md).
  - "Clean" means the best source is not shared with another SNR, no PSR/MSP/PWN overlaps, and the best source has no serious flag bits (1, 4, 14).
  - Five manual aliases were added after the first run, for W 51C, HBH 21, MSH 15-56 SNR, Kes 73 and HESS J1534-571.
  - Associations labelled "… field" are ignored.
- **To verify.** The meanings of the FL16Y flag bits, which were taken from the 4FGL paper from memory.

### D-015: T-001 E_dil working assumptions (PROPOSED, 2026-11-28)
Choices made by Claude to carry out [tasks/T-001](../tasks/T-001_E_dil_per_remnant.md); none is accepted. The results are in [results/E_dil/summary.md](../results/E_dil/summary.md).
- **E_max.** The DS-007 E_br is read as a proton energy equal to E_max, following the supervisor's identification. The column is heterogeneous: W51C may really be ~200 TeV, and W49B and Puppis A are doubtful. Alternative: re-derive the E_br values from the papers first.
- **SNRs without E_br** (12 of 23). E_max is derived as 10 GeV (D_br/D_sh,0)^(1/δ), with D_sh,0 = 10^25.8 cm²/s (the DS-007 mean log D_0, which was computed with δ = 0.3).
- **τ = t, and m fixed** within each case when the age range crosses 10⁴ yr.
- **Coverage classes.** Fermi upper edge 1 TeV(γ) and TeV upper edge 100 TeV(γ). "Measurable" means at least half a decade of coverage above E_γ,dil. "Existing data" counts confused and preliminary TeV spectra as TeV coverage.
- **Flux drop.** Photon index 2.7 between the break and E_dil, a generic value applied to all sources.
- **f_inside check.** W28, W51C and IC 443 at δ = 0.5. IC 443 uses m = 0.4, because with m = 0.5 E_max(t) is constant and t_esc is undefined. Release is from R(t_esc), with t_esc from a single power law, which is unphysical for t_esc < t_Sed.

### D-016: IC 443 best-case escape/dilution fit, working assumptions (PROPOSED, 2026-11-30)
Choices made by Claude for the IC 443 best-case fit ([scripts/model_IC443_dilution.py](../scripts/model_IC443_dilution.py), results in `results/IC443_dilution/`); none is accepted.
- **Source and geometry.** IC 443 was picked as the best T-001 candidate. t = 9487 yr and R = 7.7 pc come from DS-007. m = 0.4 replaces the table's 0.5, because with m = 0.5 E_max(t) is constant.
- **Escape history.** t_esc(E) = t_Sed (E/E_M)^(−1/β), the Celli+2019 Eq. 9 form, with E_M = 1 PeV and t_Sed = 1.6 kyr. β is fixed by t_esc(E_max) = t. The supervisor's local E_max ∝ t^((2m−1)/δ) is NOT used for the history, because it would cap all particle energies below ~1 TeV.
- **Gas.** Two geometries: uniform gas in r < R, or a thin layer ℓ = 0.1R at the shock. Confined protons count fully in both.
- **Data.** FL16Y bands from 100 MeV to 1 TeV, with the catalogue SysRel added. MAGIC 2007 and VERITAS 2009 power laws each become 2 pseudo-points (butterfly errors plus 20% cross-calibration). LHAASO-WCDA enters through its index only (second-hand; its normalisation is ~6× the IACTs). The VERITAS N0 is derived from the published F(>300 GeV).
- **Fit.** A, s and E_max are free, with E_max bounded at ≥ 3.2 GeV. The map covers δ from 0.2 to 1.0 and log D_out,0 from 24.5 to 29. Alternatives: published flux points with covariance, and free t_Sed, E_M and ℓ.

### D-017: Measurement layer before interpretation (PROPOSED, 2026-12-10)
- **Context (user).** Wants to start processing in parallel with learning the break scenarios; asked whether to redo the population E_br measurement, extend Ohira-type modelling to more SNRs, or fit each remnant with newer data.
- **Proposal (Claude).**
  - Do not re-measure E_br(t) by itself: Suzuki+2022 (38 SNRs, γ space) and Zeng+2019 already did, Shen+2026 models the trend, and DS-007 is a literature compilation plus D from R, t, m, not a new measurement.
  - Do not start scenario model fits (Ohira/Celli type) for many SNRs yet: Tang 2019 (10 SNRs), Chen+2026 (4) and Celli & Morlino 2026 (2) cover this, and the model must be chosen first (D-006).
  - Start the part every direction needs: (1) D-012 validation on IC 443 and W44; (2) union sample Suzuki+2022 ∪ DS-007 (41 SNRs) with hadronic tiers (D-007) and R, t, d ranges; (3) uniform naima fits in proton space with a flexible smoothly broken power law (E_p,br, s1, Δs, smoothness free; optional cutoff), GeV + TeV where available, with posteriors.
  - First science check from this layer: the distribution of Δs (clusters near 1, δ_D/2, 3δ_D/2, or a cutoff?), which no population study has measured in proton space.

### D-018: D-012 validation settings (PROPOSED, 2026-12-10)
- Data: FL16Y `Flux_Band` (8 bands, 50 MeV–1 TeV); the model is integrated over each band. Bands with a NaN lower error are upper limits, penalised one-sided ((m − F)/Unc⁺)² when m > F (convention recalled from 4FGL, unverified). SysRel = [0.10, 0.05 × 6, 0.10] as in D-016, unverified for FL16Y.
- Model: naima PionDecay (Kafexhiu+2014) kernel from D-016 (pion_kernel.npz, sha256 0fb1b905…). Proton SBPL (E/E_b)^−s1 [1+(E/E_b)^(Δs/w)]^−w in total energy; w = 0.1 (main) and 0.5; variant without E < 300 MeV.
- Priors flat: s1 ∈ [1.5, 3.5], Δs ∈ [0, 3], log E_b ∈ [0.3, 5]; normalisation profiled. emcee, 32 walkers × 4000 steps, burn 1/4.
- Results and verdict: [results/validation_catalogue_sed/summary.md](../results/validation_catalogue_sed/summary.md).

### D-019: Joint catalogue + TeV fits (PROPOSED, 2026-12-11)
- Model and Fermi likelihood as in D-018; normalisation A free (sampled), w = 0.1, emcee 40 × 5000.
- TeV: published power law → (i) E²dN/dE at E0 with error √((ΔN0/N0)² + 0.2²); (ii) the model's mean photon index over [Emin, Emax] vs the published index (statistical error only). Covariance between N0 and the index is ignored. The "Fermi+TeV shape" variant keeps only (ii).
- Inputs: IC 443 = the D-016 table (MAGIC 2007, VERITAS 2009, LHAASO-WCDA index only); W 51C = MAGIC Aleksić+2012 (verified by search summary); W 28 = two H.E.S.S. flux points from a search summary of the auxiliary page (UNVERIFIED; sensitivity check only).
- Not included: the W 51C LHAASO spectrum (values not retrieved); the FL16Y neighbour J1922.8+1413 ("W 51C field"); a second break or cutoff at TeV.
- Fermi sources: IC 443 J0617.2+2234e, W 51C J1923.2+1408e, W 28 J1801.3−2326e (north-east; the southern W 28 sources are separate).
- Results: [results/catalogue_tev_fits/summary.md](../results/catalogue_tev_fits/summary.md).
- **Update 2026-12-11 (rerun).** TeV inputs replaced with values read from the papers (DS-022): W 28 = the H.E.S.S. J1801−233 power law (Table 1); W 51C = MAGIC (Sect. 3) plus the LHAASO-WCDA index 2.55 ± 0.09 over 2–20 TeV, derived from the paper's LOG fit as a − b (errors in quadrature, covariance ignored). The LHAASO normalisation is not used. Finding: the DS-007 W 51C value 180 ± 45 is the LHAASO **proton break in TeV** (BPL), not a GeV break.

### D-020: Screening run and hadronic tiers (PROPOSED, 2026-12-11)
- **Sample (55).** Suzuki+2022 (38) ∪ DS-007 (23) ∪ census remnants that are clean (D-014) with best_LP_SigCurv > 5 ∪ the remnants in results/screening/hadronic_evidence.csv. Each uses the census "best" FL16Y source.
- **Fit.** As D-019 with no TeV terms; emcee 40 × 15 000; converged if τ_max < N/50.
- **Status.** *faint*: fewer than 4 bands with √TS > 2. *no break*: Δχ² (vs Δs = 0) < 4. *measured*: Δχ² ≥ 4, the 95% range of E_p,br < 1.3 dex and below 1 TeV. *needs TeV*: Δχ² ≥ 4 otherwise.
- **Tiers.**
  - H1: interaction (OH maser or broadened CO) plus a published pion bump.
  - H2: interaction only.
  - H3: weak or claimed interaction.
  - C: confused (PSR/PWN/GC/crowded field).
  - L: leptonic-favoured or PWN.
  - Y: young (cutoff regime).
  - U: no evidence collected.
- **Evidence status.** Most evidence is from Claude's memory and is flagged verify = yes. It is to be replaced by Zhou+2023, Jiang+2010 and the maser surveys (paper list A1–A3).
- **Check-first rules.** Computed in scripts/build_screening_page.py:
  - hadronic tier but no break;
  - shared Fermi source;
  - break in a C/L/Y source;
  - faint with Δχ² ≥ 9;
  - no Fermi source;
  - U with a break;
  - not converged.
- **Ages.** Suzuki+2022 Table 2 t_b (read from the local PDF; "= tp" / "= tdyn" resolved), otherwise the geometric mean of the DS-007 Manitoba range.
- Results: results/screening/; page https://claude.ai/artifact/3ALkDSsUk17XhgzEYtca1a (private).

### D-021: Injection–recovery test (PROPOSED, 2026-12-11)
- **Scope.** Remnants with status *no break* or *faint* (30).
- **Injection.** s₂ = the best no-break index on the real data; s₁ = s₂ − Δs, with Δs = 1.5 (W 44-like) or 0.8 (IC 443-like); w = 0.1. The spectrum is normalised to the real band fluxes by least squares.
- **Simulation.** Each band keeps the remnant's own relative stat errors, with SysRel added. Asymmetric Gaussian draws; real upper-limit bands stay upper limits. 100 realisations at each of E_b = 3, 5, 10, 20, 30, 50, 100, 200, 300, 500 and 1000 GeV.
- **Detection.** Δχ² ≥ 4, with a fast Nelder–Mead fit (no MCMC).
- **Classes.** Computed in scripts/build_screening_page.py:
  - *break excluded*: IC 443-like break detected in ≥ 90% over a contiguous range ≥ 0.5 dex;
  - *strong break excluded*: the same, but only for the W 44-like template;
  - *weakly limited*: W 44-like ≥ 68%;
  - *undetectable*: otherwise;
  - *break hinted*: real Δχ² ≥ 4 (faint sources).
- **Caveat.** With soft observed slopes, the W 44-like template has s₁ ≈ 1.1–1.4, harder than DSA, so it is optimistic. The IC 443-like template sets the main class.

### D-022: Step A, TeV joint fits (PROPOSED, 2026-12-11)
- **Inputs.** All TeV values are in results/catalogue_tev_fits/tev_*.csv, with their status. Where possible they come from the papers in DS-023 or from the HGPS FITS file.
  - The IC 443 v1 table is kept as tev_IC443_v1.csv. The second-hand LHAASO-WCDA index is replaced by LHAASO C0 (Table I) and HAWC PS (Table 1).
  - G349.7+0.2: N0 is derived from F(>400 GeV) and Γ, and matches HGPS exactly.
  - CTB 37A uses the dedicated 2008 H.E.S.S. spectrum; HGPS splits the region and is 2.8× fainter.
- **Energy ranges.** The upper ends of the index ranges are approximate (conservative 3–30 TeV), because the papers do not quote them uniformly.
- **Acceptance rule.** A Fermi+TeV break counts as *measured* if Δχ² ≥ 4, the 95% range is < 1.3 dex, its upper end is < 1 TeV, and χ²/ndof < 3. Otherwise the remnant is flagged.
- **Results.**
  - W 49B is measured: 163 (79–327) GeV, Δs 0.80.
  - IC 443 is tightened: 127 (94–173) GeV, Δs 0.78.
  - G349.7+0.2 is borderline (95% range 1.37 dex).
  - CTB 37A is inconsistent (χ² 39/6): TeV is a separate hard component.
  - G359.1−0.5 and W 41 show a TeV steepening that is not localised.
- **W 44.** MAGIC 2025 reports only upper limits for the NW region, so there is no TeV term for the W 44 shell.

### D-023: Step B, published flux points (PROPOSED, 2026-12-11)
- **Only IC 443 has tabulated long-exposure points:** LHAASO 2025 Suppl. Table S3 (Fermi, 16.5 yr) and Table S2 (LHAASO C0), transcribed to results/published_seds/.
- **Result.** E_p,br = 81 (67–98) GeV, Δs = 0.79 (0.72–0.88). Fermi S3 alone gives 107 (73–163) GeV.
- **The other papers are older and weaker than FL16Y.** Digitising them stops here.
- **Vector extraction is feasible** (PyMuPDF in the scratch venv; probe on Kes 17 Fig. 6) for later use if needed.

### D-024: AlmaLinux 16-yr Fermi-LAT run (PROPOSED, 2026-12-11)
- The recipe and the fixed choices are in handoff/FERMI_LAT_16YR_SED_HANDOFF.md.
- **Targets.** handoff/targets.csv, built by scripts/make_handoff_targets.py: priority 1 = W 44, IC 443; priority 2 = H1–H3 (26); priority 3 = the rest (27).
- **Choices to verify there** (diffuse model for FL16Y, file locations) are listed in its §9.

### D-025: Rule-based hadronic tiers (PROPOSED, 2026-12-11)
- **Rules.** In the docstring of scripts/hadronic_tiers.py. Output: results/tiers/hadronic_tiers.csv; parsed Jiang table: results/tiers/jiang2010_table2.csv.
- **Pion bump (H1).** Only claims checked in local papers count: Ackermann+2013 (IC 443, W 44), H.E.S.S. 2018 (W 49B, 304 MeV break), Jogler & Funk 2016 (W 51C). "Hadronic model preferred" (3C 391, HB 21, G349.7+0.2, W 41, CTB 33) is recorded but does not change the tier.
- **Judgement calls that the user and supervisor should check.**
  1. Young (< 3 kyr) remnants with strong contact (Cas A, Tycho, RX J1713, G349.7+0.2, Kes 79) keep their H tier with a "young" flag, instead of Y.
  2. A PSR/PWN overlap from the census demotes to C. This moves HB 21 and CTB 37A from H2 to C, so the overlaps must be checked.
  3. Green type C alone is only a flag: Green does not separate PWN composites from thermal composites.
  4. The Zhou 'Other' column counts as a shock tracer only for shock-specific evidence.
  5. Zhou's own survey results (Table 1 / Appendix A) are not parsed. N therefore means "not in the two compilations".
- **Result.** H1 4 (W 44, W 49B, W 51C, IC 443); H2 19; H3 4; C 13; L 4; N 7; Y 4.
- **Supersedes** the evidence part of D-020. D-007 (hadronic selection policy) is implemented in this form, pending acceptance.

### D-026: Three action classes (PROPOSED, 2026-12-11)
- **Why.** The user found 7 tiers confusing. A class should exist only if it leads to a different action.
- **Classes.**
  - **hadronic** (23): used for break → D.
  - **uncertain** (17): one concrete check can promote it, e.g. the PSR overlap for HB 21 and CTB 37A, or the Zhou survey text for H3.
  - **excluded** (15): no contact evidence, or young/cutoff.
- **Where.** scripts/hadronic_tiers.py (cls, cls_reason), the page, and the handoff targets (priority 2 = hadronic + uncertain, 38).

### D-027: Pulsar overlap check (PROPOSED, 2026-12-11)
- **HB 21.** The overlap is the MSP J2051+5050 (FL16Y J2051.7+5050, class MSP): a separate point source 1.11 deg from the centre (radius 1.00), with ~8× less energy flux than HB 21's disk (FL16Y J2044.9+5029e). It is unrelated, and HB 21's spectrum is its own.
- **CTB 37A.** The FL16Y source used for the remnant, J1714.4−3830, is class PSR (PSR J1714−3830), with a PLSuperExpCutoff spectrum.
  - Web search, 2026-12-11: a 3PC pulsar with P = 84 ms, Ė ≈ 4.7e36 erg/s, τ_c ≈ 19 kyr, at the position of CXOU J171419.8−383023. Pulsations found by Saz Parkinson+2018 (cited in Abdollahi+2020, arXiv:2006.05731; not read).
  - The earlier catalogue "break" at ~46 GeV and the inconsistent TeV fit (χ² 39/6) are explained by the pulsar's cutoff. A remnant measurement needs off-pulse data.
- **G5.4−1.2.** Same situation (own source PSR J1801−2451).
- **Rule change** in scripts/hadronic_tiers.py; the handoff §5 gains the off-pulse procedure.


### D-028: What goes to git (.gitignore policy) (PROPOSED, 2026-12-11)
- **Tracked:** code (scripts/), notes, provenance (incl. prompt log), rationale/next_steps, tasks, small tables/JSON, key figures, talk sources (talk_2026-12-08/project), .claude/settings.json and hooks.
- **Not tracked:** data/raw/ (immutable; sha256 in data_registry.md and manifests/), all PDFs and FITS, results/screening/chains, caches.
- **Confidential, never push:** supervisor_documents/ (supervisor's unpublished material).
- **overleaf/** is a separate git repo with its own Overleaf remote, so it is excluded to avoid a nested repo.
- Dry run: 206 files, about 9 MB.
- **User decision (2026-12-11):** nothing HTML is ignored (built talk HTML, 12 MB, is tracked) and all figures are tracked (figures/seminar_2026-12-08, 9 MB, included).
