# SNR diffusion project: instructions for Claude

The project constrains the cosmic-ray diffusion coefficient around **hadronic** SNRs from breaks in their γ-ray spectra, using Fermi-LAT and naima. Read [rationale.md](rationale.md) for the science and [next_steps.md](next_steps.md) for the current plan before doing substantive work.

## Provenance is mandatory

The user requires every prompt, decision and action to be traceable over time. See [provenance/README.md](provenance/README.md).

- **Prompts** are logged automatically by the `UserPromptSubmit` hook into `provenance/prompts/`. Do not edit past entries. To learn the current prompt ID (`P-NNNN`), read the last line of `provenance/prompts/prompt_log.jsonl`.
- **After each meaningful action**, append an entry to `provenance/timeline.md` under today's date: what was done, the files touched, and the triggering `P-`/`D-` IDs.
- **Every choice** (methods, cuts, parameters, catalogue versions) goes into `provenance/decisions.md` with an ID, a status and who decided. Mark your own suggestions `PROPOSED`. Only the user or supervisor can make a decision `ACCEPTED`. Supersede decisions; never delete them.
- **Every external dataset** goes into `provenance/data_registry.md` (URL, version, UTC date, sha256) before it is used. `data/raw/` is immutable.
- When a decision changes the science or the plan, update `rationale.md` or `next_steps.md` as well.

## Working conventions

- Mark literature references you have not verified as such. Do not invent bibliographic details.
- Downloaded files go in their own new directory under `data/raw/`. Run Python that reads them with `-I`.
- Distinguish between the γ-ray break $E_{\gamma,\rm br}$ and the proton break $E_{p,\rm br}$ everywhere.
