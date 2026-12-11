# First pass: Green 2024 × Fermi-LAT FL16Y cross-match

*2026-10-16, prompt P-0013. Scripts: [crossmatch_green_fermi.py](../../scripts/crossmatch_green_fermi.py) and [compare_suzuki.py](../../scripts/compare_suzuki.py). Decision on matching rules: D-014.*

## Inputs

- **Green catalogue of Galactic SNRs**, 2024 October version: 310 SNRs (DS-003). Aliases come from Green's names page (DS-009) plus a small manual map in the script.
- **Fermi-LAT 16-year source list FL16Y**: `fermi/gll_psc_v41.fit`, 7224 sources, data from 2008-08-04 to 2024-08-02 (DS-008).
- **Suzuki+2022 sample** (38 SNRs), transcribed from their Table 1: [literature/suzuki2022_sample.csv](../../literature/suzuki2022_sample.csv).

## Method

A Fermi source matches an SNR if

$$\text{sep} \le R_{\rm SNR} + r_{\rm Fermi} + 0.1^\circ$$

- $R_{\rm SNR}$ is Green's semi-major axis. Green gives no position angle, so the ellipse is treated as a circle.
- $r_{\rm Fermi}$ is the 95% error semi-major axis for a point source, or the template size for an extended source.

Independently, the Fermi `ASSOC1`/`ASSOC2` names are resolved to Green names. Each SNR is then assigned to the strongest evidence tier available:

| Tier | Meaning |
|---|---|
| A | Fermi class `SNR` (identified) or `snr` (associated), named to this SNR |
| B | Fermi class `spp` (SNR or PWN, association by spatial overlap only), named to this SNR |
| C | Positional overlap only, with an unassociated source or with an SNR-class source named after a different SNR |
| D | The named counterpart is a PWN or pulsar |
| E | Only sources of other classes overlap (pulsars, blazars, …) |
| F | No Fermi source overlaps |

An SNR counts as **clean** if its best-matching Fermi source satisfies all of these:
- it is not shared with another SNR;
- no pulsar, MSP or PWN overlaps the SNR;
- it carries none of the serious analysis flags 1, 4 or 14. Their meanings are taken from the 4FGL definitions, *from memory, to be verified for FL16Y*.

## Results

| Tier | All | In Suzuki | Not in Suzuki | Clean | Clean, not in Suzuki |
|---|---|---|---|---|---|
| A: SNR/snr class | 37 | 29 | 8 | 25 | 6 |
| B: spp | 92 | 5 | 87 | 24 | 22 |
| C: positional | 51 | 2 | 49 | 7 | 7 |
| D: PSR/PWN counterpart | 7 | 0 | 7 | – | – |
| E: other classes only | 35 | 2 | 33 | – | – |
| F: none | 88 | 0 | 88 | – | – |
| **Total** | **310** | **38** | **272** | | |

- **Sanity check.** 36 of Suzuki's 38 SNRs are recovered in tiers A–C. The other two, CTB 37A and RCW 103, fall in tier E, because FL16Y now associates their sources with PSR J1714−3830 and HESS J1616−508 (a PWN) respectively. This is worth noting for any hadronic sample.
- **Confusion is the norm** among the 180 SNRs in tiers A–C:
  - 50 share their best Fermi source with another SNR (large templates in the inner Galaxy);
  - 74 have serious analysis flags;
  - 25 overlap a pulsar or PWN.
- **What is genuinely new.** 35 SNRs are clean and not in Suzuki's sample. Only **11** of these are detected above 10σ, and only **5** of those are significantly curved (`LP_SigCurv` > 3).

Clean, above 10σ and not in Suzuki:

| SNR | Name | Tier | Signif. (σ) | Curvature (σ) | $E_{\rm peak}$ (GeV) | Extended | Note (Claude, from memory; to verify) |
|---|---|---|---|---|---|---|---|
| G328.4+0.2 | MSH 15-57 | C | 46.5 | 6.6 | 1.0 | yes | PWN-dominated composite, so likely not hadronic |
| G351.0−5.4 | – | C | 35.0 | 0.8 | – | yes | |
| G0.3+0.0 | – | C | 27.5 | 12.7 | 1.9 | no | Galactic Centre region; heavy confusion |
| G279.0+1.1 | – | A | 20.5 | 4.1 | 41 | yes | dedicated Fermi studies exist |
| G296.5+10.0 | PKS 1209−51/52 | A | 18.5 | 0.8 | 50 | yes | |
| G17.8+16.7 | – | C | 15.1 | 0.6 | – | yes | |
| G65.7+1.2 | DA 495 | B | 13.9 | 4.6 | 0.6 | no | PWN, so likely not hadronic |
| G332.5−5.6 | – | B | 13.6 | 0.5 | 0.005 | yes | |
| G189.6+3.3 | – | B | 11.4 | 1.9 | 1.0 | no | next to IC 443; modelled in Chen+2026 |
| G127.1+0.5 | R5 | B | 11.2 | 4.9 | 0.2 | no | |
| G357.7−0.1 | MSH 17-39 (Tornado) | A | 10.0 | 2.2 | 0.2 | no | OH maser / molecular-cloud interaction reported |

## Interpretation

- The catalogue adds **about 10 usable SNRs** beyond Suzuki's sample. Several of them are PWN-dominated or sit in heavily confused regions.
- After requiring molecular-cloud interaction (the hadronic selection), probably only **a handful** remain. Several of those already have dedicated papers, which still needs checking.
- This supports re-scoping Step 1 (**D-013**): a γ-ray re-analysis of the whole catalogue adds little. The value lies in the environment and the conversion to $D$, applied to the existing sample plus these few additions.

## Output files

All in `results/census/`:
- `green_fermi_census.csv`: one row per SNR, with its tier, counts, best-source spectral parameters and confusion flags
- `census_vs_suzuki.csv`: the same, plus an `in_suzuki` column
- `green_fermi_pairs.csv`: one row per SNR–Fermi source pair
- `fermi_snrclass_unmatched.csv`: Fermi SNR-class sources with no Green match (6: four in the LMC, HESS J1614−518 and G51.26+0.11)
- `summary.md` and `vs_suzuki.txt`: the raw script outputs

## Known limitations

- The Green ellipse is treated as a circle, which is generous for elongated SNRs. A 0.1° margin is added.
- The flag-bit meanings are taken from the 4FGL paper from memory and need verifying for FL16Y.
- "Best source" means the most significant matched source. SNRs with emission split over several sources need a manual look.
- No check yet for molecular-cloud interaction, nor for whether a dedicated publication already exists.
