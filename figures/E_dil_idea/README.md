# Figures: The Diluted Tail

- Page: [https://claude.ai/artifact/Pgnv9Ho1JJ91BV46cPLfkT](https://claude.ai/artifact/Pgnv9Ho1JJ91BV46cPLfkT) (private until shared); source `notes/E_dil_idea/index.html`, 2026-11-30.
- Archived 2026-12-01. Machine-readable details (hashes, inputs): `metadata.json`.

## E_dil_vs_age.png
**E_dil vs SNR age, scenarios A and B** (First results (T-001)). Status: toy feasibility estimate, not a result about D (decision D-015, PROPOSED).

Proton energy vs SNR age for the 23 SNRs of DS-007. Black squares: E_max (filled = table E_br read as a proton energy; open = derived from D_br with D_sh,0 = 10^25.8). Left panel: scenario A (D_out = D_sh, table m); blue point = E_dil for delta = 0.5, thin bar = age/distance range, light band = delta 0.7 (low) to 0.3 (high). Right panel: scenario B with D_out,0 = 1e26 (orange, shifted left) and 1e27 (green, shifted right); points equal to E_max mean dilution starts at the break. Shading: Fermi-LAT (blue) and TeV (green) reach in proton energy; dotted = half a decade below each upper edge.

- Script: `scripts/plot_E_dil.py`; regenerate: `python -I scripts/plot_E_dil.py results/E_dil/E_dil_table.csv results/E_dil/E_dil_vs_age.png`
- Upstream: scripts/compute_E_dil.py (T-001)
- Copied from `results/E_dil/E_dil_vs_age.png`; created 2026-11-28; sha256 `49a25f97983687c5…`

![E_dil vs SNR age, scenarios A and B](E_dil_vs_age.png)

## E_dil_ladder.png
**E_max and E_dil per SNR, one row per remnant** (not on the page (companion figure, added 2026-12-01)). Status: toy feasibility estimate, not a result about D.

Same numbers as E_dil_vs_age.png, redrawn with one row per SNR sorted by age. Square: E_max. Blue: scenario-A E_dil (delta = 0.5) joined to E_max, light band delta 0.7-0.3. Orange/green: scenario-B E_dil for D_out,0 = 1e26/1e27 (open = at the break). Right column: age, TeV-spectrum status, PSR/PWN confusion.

- Script: `scripts/plot_E_dil_ladder.py`; regenerate: `python -I scripts/plot_E_dil_ladder.py results/E_dil/E_dil_table.csv results/E_dil/E_dil_ladder.png`
- Upstream: scripts/compute_E_dil.py (T-001)
- Copied from `results/E_dil/E_dil_ladder.png`; created 2026-12-01; sha256 `450cf6d437357772…`

![E_max and E_dil per SNR, one row per remnant](E_dil_ladder.png)

## fig3_E_t_plane.png
**Toy model energy-time plane** (Background figures). Status: illustrative toy model.

Toy model, energy-time plane: confined (blue), escaped but inside (orange), diluted (green). Scenario A on the left, B (D_out = 100 D_sh) on the right. Illustrative parameters, not a fit.

- Script: `scripts/plot_escape_explainer.py`; regenerate: `python -I scripts/plot_escape_explainer.py notes/figs_escape`
- Upstream: notes/2026-11-27_escape_dilution_explainer.md
- Copied from `notes/figs_escape/fig3_E_t_plane.png`; created 2026-11-27; sha256 `e81dfe0306d311a9…`

![Toy model energy-time plane](fig3_E_t_plane.png)

## spectrum_regimes_sketch.png
**Schematic of the three spectral regions** (Background figures). Status: schematic, not a fit.

Schematic proton spectrum: confined (< E_br), transition (escape history), diluted tail (extra 3 delta/2). Parameters s = 2.2, delta = 0.5, m = 0.5; the transition steepening of 0.4 is arbitrary. Not a fit.

- Script: `scripts/sketch_spectrum_regimes.py`; regenerate: `python -I scripts/sketch_spectrum_regimes.py notes/spectrum_regimes_sketch.png`
- Upstream: notes/2026-11-27_celli_note_reply.md
- Copied from `notes/spectrum_regimes_sketch.png`; created 2026-11-27; sha256 `cef03447551e2304…`

![Schematic of the three spectral regions](spectrum_regimes_sketch.png)
