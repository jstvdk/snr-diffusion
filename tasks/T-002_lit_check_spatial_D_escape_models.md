# T-002: Has anyone already done this? Literature check for spatially dependent escape/dilution modelling around SNRs

*Task description for an agent. Written 2026-12-01. Status: OPEN.*

## Goal (one sentence)

Find out, thoroughly, whether published work already does what we plan: use a
**spatially (and possibly time-) dependent diffusion coefficient around an
SNR** to predict **where in energy and when** escaped protons stop
illuminating the emitting gas, and use that to **measure D (and δ) from
observations**. Report what exists, how close it is, and what (if anything)
is still new.

The solver itself is **not** part of this task. It will only be built if this
check leaves a clear gap.

## Background (read first)

Read `CLAUDE.md` (provenance rules), `rationale.md`, and these:
- `notes/2026-11-27_celli_note_reply.md`: the supervisor's slope idea, where
  the steepening above the break is Δq = 3δ/2 from dilution; scenarios A and B.
- `results/E_dil/summary.md` (T-001): E_dil per remnant.
- `notes/E_dil_idea/index.html`: the earlier novelty check. Its prior-work
  table is the starting point: do not repeat it, extend it.
- `notes/IC443_best_case/index.html` and `scripts/model_IC443_dilution.py`:
  the IC 443 fit.

Key results so far, which define what "already done" means:
1. With the supervisor's D_sh(E_max) = m²R²/[8(1−m)t], protons at the break have
   spread only over r_d ≈ 0.2–0.5 R. The clean 3δ/2 tail therefore starts at
   a separate energy E_dil > E_max, unless D outside ≫ D at the shock.
2. For IC 443 (Fermi + TeV), "break = E_max with D_out = D_sh in uniform gas"
   is excluded. Uniform gas needs D_out(≈260 GeV) ≈ 10²⁷–10²⁷·⁵ cm²/s, which
   is 15–50× D_sh. A thin dense layer allows D_out ≈ D_sh.
3. δ and D_out,0 are degenerate in a single spectrum. Only D_out at the break
   energy is robust.

## The planned work whose novelty must be checked

A 1D radial, time-dependent diffusion solver (test-particle, no losses) with:
- Escape history: release at R(t_esc(E)), with t_esc(E) from E_max(t), in
  the Celli+2019 form.
- Configurable D(r, E, t):
  - two zones (suppressed D near the shock, larger D outside);
  - a suppressed-D halo of radius r_h with Galactic D beyond;
  - a halo that decays in time as the turbulence damps.
- Gas geometries: uniform sphere, thin shell, or a cloud offset from the
  shell.
- Outputs:
  - the spectrum in the gas and the local photon index Γ(E) at different
    ages;
  - E_br(t) and E_dil(t);
  - GeV vs TeV radial profiles (size against energy);
  - the illumination of clouds at known distances.
- Use:
  - interpret "D_out ≈ 10²⁷ at the break" as a halo or the ambient medium;
  - measure r_d(E) from clouds at known distances (W28-type);
  - break the δ–D degeneracy with morphology;
  - compare E_br(t) with the 23-remnant table;
  - make predictions for H.E.S.S./CTAO.

## Questions to answer (each with verified references)

**Q1. Spatially dependent or two-zone D around SNRs with escape.** Who has
modelled escape from an SNR with D varying in space (two-zone, halo, or a
self-generated, time-dependent D) and computed γ-ray spectra and/or
morphology?
- Known starting points:
  - RATPaC: Telezhinsky, Brose, Pohl, Sushch; Brose+2020 arXiv:1909.08484;
    Brose+2021 arXiv:2108.10773.
  - Telezhinsky, Dwarkadas & Pohl 2012 (arXiv:1112.3194).
  - Zhang & Chen 2016 (arXiv:1510.01893).
  - Nava+2016/2019 and Malkov & Diamond 2013 (self-generated, non-linear).
  - Celli+2019 (arXiv:1906.09454), and any Celli/Morlino follow-ups.
  - **Celli & Morlino 2026 (arXiv:2609.35093)**: IC 443 and W51 C fitted
    with the Celli escape model. Already summarised in
    `literature/celli_morlino2026.md` (closeness 3); check its full text,
    figures and the papers citing it.
  - Chen+2026 (arXiv:2608.18954; `literature/chen2026.md`) and the LHAASO
    C0/C1 interpretation paper arXiv:2611.24300.
- For each, record:
  - Is D a function of r, t, or both?
  - Is escape tied to E_max(t)?
  - Is the gas geometry varied?
  - Do they predict the *position* of the spectral steepening (E_dil vs
    E_max)?
  - Do they fit real SNRs?

**Q2. Two readings of the break.** Who interprets the observed GeV break as
- the confinement limit (E_max),
- the dilution scale (√(4D(E)t) ≈ R, e.g. Li, Liu & Giacinti 2024/2025), or
- explicitly both, with a second feature predicted between them?

Check the Li+ formula in the full text, not only in snippets. Has anyone
tested the two readings against each other with Fermi + TeV data, for IC 443
or any other source?

**Q3. Using the slope above the break to get δ.** Who uses the steepening
above the break (3δ/2 for a burst, δ for continuous escape, or other) to infer
the energy dependence of D near SNRs? Do they account for:
- the escape-history term?
- the δ–D degeneracy?
- thin vs filled gas, where the slope is ≈ δ/2 vs 3δ/2?

Read Tang 2019 (arXiv:1707.00958) in full: it reports less spectral diversity
than escape models predict.

**Q4. Clouds at known distances as a measurement of D(E).** Who uses several
clouds at different distances from one SNR (W28 north/south, W44, IC 443,
W51C, and others) to infer D(E) and δ from energy-dependent illumination? Did
they use a moving shell source and/or a spatially varying D?

**Q5. Energy-dependent morphology around SNRs.** Who predicts or measures how
the γ-ray size grows with energy (GeV vs TeV) around middle-aged SNRs as a
diffusion probe? Look for "SNR halo", "escaped CR halo", "energy-dependent
morphology", and pulsar-halo-style two-zone models applied to SNRs.

**Q6. Population studies.** Who compares a model E_br(t) or slope(t) with a
sample of SNRs (Suzuki+2022; Zeng+2019; Tang 2019; Chen+2026 arXiv:2608.18954
in `literature/chen2026.md`)? Did anyone separate E_max(t) from E_dil(t) in a
population?

**Q7. Codes available.** Which codes could do this, and are they public?
- Candidates: RATPaC (public?), CRIPTIC (public, Bitbucket), CRPropa 3.2
  (stock DiffusionSDE assumes spatially constant diffusion eigenvalues; a 2024
  generalised solver is arXiv:2410.01472), GALPROP and DRAGON2 (allow
  position-dependent D?), and any public SNR-escape codes on GitHub.
- For each, record: public?, spatial D?, time-dependent?, SNR source term?,
  and the effort to adapt.

## Search strategy

- Use several tools: web search (extended mode for niche questions), the
  arXiv listing and abstract pages, ADS or Semantic Scholar pages where
  reachable, and **forward citations** of the key papers. The papers that
  cite Celli+2019, Brose+2020, Ohira+2011, Gabici+2009 and Li+2024 are the
  most likely places for a recent overlap.
- Cover 2009 → 2026. Weight 2023–2026 heavily: ICRC 2023/2025 proceedings,
  TeVPA, and Gamma 2024/2026.
- Suggested search terms, combined with "supernova remnant":
  - two-zone diffusion
  - spatially dependent diffusion
  - escaping cosmic rays halo
  - energy-dependent morphology
  - molecular cloud illumination distance
  - spectral steepening above the break diffusion index
  - E_max versus diffusion length break
  - slow diffusion zone
  - self-confinement escape
  - time-dependent diffusion coefficient
- Read **full text** (arXiv HTML/PDF) for anything that looks close, i.e.
  scores 3 or 4 below. Abstract-only judgements are allowed only for clearly
  distant work, and must be marked as such.
- Watch the supervisor's own related work: the supervisor is preparing a paper on this
  topic. Note anything by Vink et al. that overlaps.

## Deliverables

1. **`literature/T-002_prior_work.md`**, the main output, with:
   - one table row per relevant paper or code: reference (arXiv ID / DOI),
     what it does, D(r, t)?, escape history?, gas geometry?, data fitted?,
     closeness score, and status (verified full text / verified abstract /
     unverified);
   - a short answer to each of Q1–Q7;
   - a **verdict**:
     - which parts of the planned work are already done (cite);
     - which are partly done;
     - which appear new.
     State the confidence level and what was not searched.
2. **`literature/T-002_search_log.md`**: every query (tool, date, mode) and
   what it returned, so the search can be audited and repeated.
3. **Closeness scale:**
   - 0 = unrelated;
   - 1 = shares one ingredient;
   - 2 = same physics, different goal;
   - 3 = same goal, different method or data;
   - 4 = essentially the same work.
   Anything scored 4 must be flagged at the top of the verdict.
4. A timeline entry in `provenance/timeline.md`.

## Rules

- Follow `CLAUDE.md`.
- **Never invent references.** Every bibliographic detail must come from a
  page you actually opened. Mark it verified (full text or abstract) or
  unverified.
- Do not modify `data/raw/`, `supervisor_documents/`, or existing results.
- Downloaded PDFs go in their own new directory under `data/raw/`, registered
  in `provenance/data_registry.md`. Read them with `python -I` tools.
- Do not contact anyone, post anything, or send queries containing private
  project details. Search with generic physics terms only.
- Keep the two δ's apart: Celli's δ (the time decay of p_max) vs the energy
  index of D. Keep the γ-ray and proton breaks distinct.
- Questions for the user go at the end of `T-002_prior_work.md`.
