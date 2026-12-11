# Green x Fermi cross-match summary

- Green catalogue: 2024 October version, 310 SNRs
- Fermi catalogue: gll_psc_v41.fit (v41), 7224 sources
- Rule: sep <= R_snr(semi-major) + r_fermi(95% ellipse or template) + 0.10 deg

## Categories (one per SNR, strongest evidence wins)

| Category | N | Meaning |
|---|---|---|
| A_snr_class | 37 | Fermi CLASS1 = SNR (identified) or snr (associated), named to this SNR |
| B_spp | 92 | Fermi CLASS1 = spp (SNR/PWN ambiguous, association by spatial overlap only), named to this SNR |
| C_positional | 51 | No class SNR/snr/spp association, but unassociated/unk or SNR-class (other name) source(s) overlap |
| D_psr_pwn | 7 | Named counterpart is a PWN or pulsar (emission likely not from the SNR shell) |
| E_other_class_only | 35 | Only overlapping sources of other classes (pulsars, blazars, ...) |
| F_none | 88 | No Fermi source overlaps |

## Among A + B + C (180 SNRs)

- with a PSR/MSP/PWN source overlapping: 25
- best source shared with other SNRs: 50
- best source is a 'c' source (confused with diffuse): 0
- best source has non-zero analysis Flags: 126
- best source has serious Flags (bits (1, 4, 14)): 74
- clean (not shared, not 'c', no serious Flags, no PSR/PWN overlap): 56
- best source extended: 66
- best source curved (LP_SigCurv > 3): 110
- best source curved (LP_SigCurv > 5): 53
- best source with >= 4 significant bands (sqrt(TS) > 2): 102
- associated SNRs whose named source lies outside the geometric radius: 0

## Reverse check

- Fermi SNR/snr/spp-class sources matching no Green SNR: 6 (see fermi_snrclass_unmatched.csv)
