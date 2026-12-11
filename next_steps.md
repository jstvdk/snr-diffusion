# Next steps: Stage 1 (census) and the Stage 3 feasibility check

*Created 2026-10-15 from prompt P-0001. Tick items off here and log each completed action in [provenance/timeline.md](provenance/timeline.md).*

The aim of "step 1" is to answer, with numbers, the question **"How many Galactic SNRs can we recover from the Fermi-LAT catalogue, how many look hadronic, and is the catalogue SED good enough to measure a break?"**

---

## A. Inputs and decisions needed from you or the supervisor

Each item is also tracked in [provenance/decisions.md](provenance/decisions.md) under the decision ID shown.

### Blocking: needed to start Stage 1

| # | What | My recommendation | Decision ID |
|---|---|---|---|
| 1 | **Fermi catalogue file** | 4FGL-DR4 FITS (the current `gll_psc_v*.fit`), plus the matching archive of extended-source templates. You send it, or I download it from the FSSC; either way I record the version and checksum. | D-003 |
| 2 | **SNR base catalogue** | **Green (2024), 310 SNRs** as the master list. Exclude SNR candidates in the first pass. Supplement with the tables below (item 3). | D-004 |
| 3 | **Supplementary catalogues** | **Zhou et al. (2023, ApJS)**: SNR–molecular-cloud associations with machine-readable tables (149 SNRs; probably limited to the northern-plane footprint of the MWISP CO survey, to check). **SNRcat** (U. Manitoba): ages, distances and high-energy notes (check that it is still maintained). **Jiang et al. (2010)** list of SNRs interacting with clouds (masers, broad lines) for the southern sky. | D-004 |
| 4 | **The supervisor's compilation** (RECEIVED 2026-10-26 as DS-007; still missing: a reference and γ/proton type for each $E_{\rm br}$; see `results/supervisor_table/notes.md`) | The plot's data (source list, $E_{\rm br}$ values and references). Needed to: (i) seed the "already published" column; (ii) learn whether $E_{\rm br}$ is the γ-ray break or the proton break; (iii) see where the ages came from. | — |
| 5 | **Version control** | Run `git init` in this folder. Git gives a timestamped record of every file change and complements the provenance logs. | D-010 |
| 6 | **Python environment** | A dedicated conda environment (e.g. `snrdiff`) with `astropy`, `numpy`, `scipy`, `matplotlib`, `astroquery`, `naima` and `emcee`. `fermitools`/`fermipy` only come in at Stage 4. Tell me if you already have an environment or a cluster I should use. | D-011 |

### Needed before Stages 2, 3 and 5 (not blocking now)

| # | What | My recommendation | Decision ID |
|---|---|---|---|
| 7 | **Hadronic selection policy** | **Environment first.** Require documented SNR–cloud interaction (OH 1720 MHz maser, broadened CO, NIR H₂, or a γ-ray/CO spatial match). Use the spectrum (curvature, soft index above the peak) as a secondary criterion. Keep two tiers: *confirmed* and *probable*. | D-007 |
| 8 | **Mapping from $E_{\rm br}$ to $D$** | Which mechanism does the supervisor have in mind: escape or confinement ($D \approx \xi R^2/t$) or ion–neutral damping? This decides which extra parameters the census must collect ($n$, $B$, $R$, $u_{\rm sh}$, SNR–cloud distance, ionisation). Default: collect all of them. | D-006 |
| 9 | **Age scope** | Everything, with the < 3–4 kyr range flagged as a priority. Caveat: in young SNRs the feature is usually an acceleration cutoff, not a transport break (rationale §2.2c). | D-009 |
| 10 | **Novelty with respect to Suzuki et al. (2022)** | Frame the novelty as (i) a homogeneous re-derivation with DR4, (ii) the per-source conversion to $D(E)$, and (iii) new sources. Confirm with the supervisor. | D-008 |

---

## B. Work plan

### B0. Setup (½ day)

- [ ] `git init` (once item 5 is approved), with a `.gitignore` for large data
- [ ] Create the folders: `data/raw/` (immutable, with checksums), `data/derived/`, `scripts/`, `notebooks/`, `results/`
- [ ] Create the Python environment and record the package versions (`provenance/environment.txt`)

### B1. Get the catalogues (½ day)

- [ ] 4FGL-DR4 FITS and extended templates → `data/raw/fermi/`
- [ ] Green 2024 (MRAO web tables or VizieR) → `data/raw/green2024/`
- [ ] Zhou et al. 2023 machine-readable tables → `data/raw/zhou2023/`
- [ ] SNRcat export, if the site is still live → `data/raw/snrcat/`
- [ ] Jiang et al. 2010 table (transcribe it if no machine-readable version exists) → `data/raw/jiang2010/`
- [ ] Register each one in [provenance/data_registry.md](provenance/data_registry.md): URL, version, date, sha256

### B2. Master SNR table (1 day)

Parse Green into one row per SNR with:
- name and aliases (W44, IC 443, …)
- $l$, $b$, angular size (major × minor, arcmin)
- type (S/C/F)
- 1 GHz flux and spectral index

Then add columns from the supplementary catalogues, each with its reference:
- **molecular-cloud interaction:** flag, evidence type, tier
- **age:** value, range, method
- **distance:** value, range, method

### B3. Cross-match with 4FGL-DR4 (1–2 days)

1. **Association-based match.** Use the 4FGL `ASSOC1`/`ASSOC2` fields against Green names and aliases, and the `CLASS1` values `SNR` (identified), `snr` (associated) and `spp` (SNR/PWN ambiguous).
2. **Geometric match.** A 4FGL position, or an extended template, that overlaps the Green ellipse plus a margin. Proposed margin: the 95% error ellipse plus 0.1°; to be agreed.
3. **Confusion flags:**
   - `PSR`/`psr`/`PWN`/`pwn` sources inside the SNR
   - more than one 4FGL source per SNR
   - `c` sources (confused with diffuse emission)
   - non-zero analysis `Flags`
4. **Per-SNR record**, from columns to check against the FITS header: the matched 4FGL sources, whether a source is extended, `Signif_Avg`, `SpectrumType`, the PL/LP/PLEC parameters, `LP_SigCurv`, `LP_EPeak`, `Flux_Band`/`nuFnu_Band` with their uncertainties and the upper-limit convention, the number of significant bands, and `ASSOC_TEV`.
5. **TeV counterparts.** Record HGPS, 1LHAASO, 3HWC and TeVCat counterparts as a column for later. They are not used in Stage 1.

### B4. Literature status (1–2 days, run alongside B3)

- [ ] For each matched SNR, record whether a dedicated GeV spectral study exists, whether it reports a break or cutoff, the value, and the reference
- [ ] Seed this from the supervisor's list, Zeng et al. 2019 (35 SNRs) and Suzuki et al. 2022, then fill the rest with ADS searches

### B5. Funnel and summary (½ day)

Produce one table and figure showing the selection funnel:

**N(Green) → N(4FGL counterpart) → N(clean association) → N(MC interaction) → N(significant curvature) → N(no dedicated study)**

Also plot the census on the $E_{\rm peak}$ (from 4FGL `LP_EPeak`) versus age plane, as a quick look at whether a trend appears even at catalogue level.

### B6. Feasibility check of the catalogue SED (1–2 days)

Before trusting catalogue SEDs for unpublished sources, **validate the method on known ones**:

- [x] (2026-12-10, FL16Y; see results/validation_catalogue_sed) Fit naima `PionDecay` with a broken-power-law proton spectrum to the **4FGL band fluxes alone** for W44 and IC 443, and if possible W51C and W28. (W51C, W28 and IC 443 + TeV done 2026-12-11: results/catalogue_tev_fits)
- [ ] Compare $E_{p,\rm br}$ and the indices with the dedicated analyses (e.g. Ackermann et al. 2013).
- [ ] **Go / no-go:**
  - If the catalogue-SED breaks agree within uncertainties, use the catalogue route for the bright unpublished candidates.
  - If not, plan dedicated fermipy analyses (Stage 4) for the shortlist.
- [ ] Then try 2–3 unpublished candidates from B5.

### Definition of done for Step 1

- `results/census/census_table.{fits,csv}` and the funnel figure
- The validation fits (B6), with a short go/no-go note
- An updated [rationale.md](rationale.md) §5 (feasibility) with real numbers in place of the guesses
- Every input in the data registry, and every decision in the decision log

Rough effort: **about 1–1.5 weeks** of focused work once items 1–6 are settled.
