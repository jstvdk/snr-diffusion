# D-012 validation: proton breaks from FL16Y catalogue band fluxes alone (IC 443, W 44)

*2026-12-10, Claude. Script: [scripts/validate_catalogue_sed.py](../../scripts/validate_catalogue_sed.py). Outputs: [fits.csv](fits.csv), [summary.json](summary.json), [validation_sed_profile_posterior.png](validation_sed_profile_posterior.png). Settings: D-018 (PROPOSED).*

**Method.** The 8 FL16Y band photon fluxes (50 MeV–1 TeV, 16 yr) were fitted with π⁰-decay γ-rays (naima Kafexhiu+2014 kernel, reused from `results/IC443_dilution/pion_kernel.npz`). The proton spectrum is a smoothly broken power law in total proton energy, (E/E_b)^−s1 [1+(E/E_b)^(Δs/w)]^−w. The model is integrated over each band. Upper-limit bands are treated one-sided, and the relative systematics are added in quadrature. Sampling uses emcee (32 walkers × 4000 steps; τ_max ≤ 120, acceptance 0.54–0.61). All E_b below are **proton** energies.

| Source | Run | E_p,br median (16–84%) [GeV] | 95% | Δs median (95%) | s1 / s2 | χ²/ndof | Δχ² vs PL |
|---|---|---|---|---|---|---|---|
| W 44 | w = 0.1, all bands | **20 (16–28)** | 12–42 | 1.5 (1.0–2.1) | 1.98 / 3.43 | 3.4/4 | 47.6 |
| W 44 | w = 0.5 | 21 (15–33) | 12–52 | 1.7 (1.2–2.4) | 1.90 / 3.55 | 4.2/4 | 46.7 |
| W 44 | w = 0.1, E > 300 MeV | 20 (16–28) | 13–42 | 1.5 (1.0–2.1) | 1.97 / 3.44 | 3.1/2 | 46.6 |
| IC 443 | w = 0.1, all bands | **132 (58–330)** | 29–600 | 0.76 (0.45–2.6) | 2.28 / 3.00 | 2.7/4 | 35.2 |
| IC 443 | w = 0.5 | 177 (58–410) | 23–680 | 0.93 (0.6–2.7) | 2.25 / 3.14 | 2.8/4 | 35.1 |
| IC 443 | w = 0.1, E > 300 MeV | 99 (44–270) | 23–550 | 0.76 (0.46–2.6) | 2.24 / 2.93 | 1.3/2 | 36.5 |

Profile χ² over E_b (w = 0.1): W 44 1σ 14–25 GeV, 2σ 11–35 GeV; IC 443 1σ 50–160 GeV, 2σ 28–400 GeV.

**Comparison with published values** (status as recorded in the script):
- **W 44.** Ackermann+2013 E_br ≈ 22 GeV (partly confirmed) lies at the centre of the posterior. Their s2 − s1 (from memory, unverified) agrees within 1σ. Our s1 ≈ 2.0 is lower than the remembered 2.36 (unverified). Malkov+2011 (~7 GeV, Δs = 1 by construction, older data) is excluded at > 3σ in this parametrisation.
- **IC 443.** Both published values lie inside our 2σ range: Ackermann+2013 ≈ 240 GeV at Δχ² ≈ 2, and Abdo+2010 69 GeV (snippet, unverified) at Δχ² < 1. The catalogue cannot tell them apart.

## Verdict (go / no-go)

- **Go for breaks with E_p,br ≲ 50 GeV (E_γ,br ≲ 5 GeV).** W 44 is recovered to ±0.15 dex, and Δs is constrained to ±0.3. The result is insensitive to the smoothness and to dropping the bands below 300 MeV.
- **Not enough alone for E_p,br ≳ 100 GeV.** Only 1–2 catalogue bands lie above the γ-ray break, so E_b and Δs are degenerate (the banana in the posterior panel), and E_b is uncertain by a factor of about 3 at 1σ. Δs, the quantity D-017 wants to classify, is then essentially unconstrained (0.45–2.6). TeV data or finer LAT bins above 10 GeV are needed there. This matches the rationale §5 expectation (a factor of 2–3).
- These are the two brightest hadronic SNRs. Fainter sources will do worse.

**Caveats.**
- SysRel values are those of D-016 and are not verified against the FL16Y paper.
- The UL convention is recalled from the 4FGL papers.
- Proton energy is total energy, whereas Ackermann+2013 fit in momentum (≈ equal above 10 GeV).
- The cross-sections differ (Kafexhiu+2014 here).
- The Ackermann+2013 full text was not read (fetch refused by the auto-mode classifier).
