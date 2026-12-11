# Figures: IC 443 Dilution Test

- Page: [https://claude.ai/artifact/451AWYSxPjsFfdtRx9N4qx](https://claude.ai/artifact/451AWYSxPjsFfdtRx9N4qx) (private until shared); source `notes/IC443_best_case/index.html`, 2026-11-30.
- Archived 2026-12-01. Machine-readable details (hashes, inputs): `metadata.json`.

## fig1_sed.png
**IC 443 SED with three escape/dilution pictures** (Result 1). Status: toy-model fit, not a measurement of D (decision D-016, PROPOSED).

FL16Y Fermi-LAT bands + MAGIC/VERITAS power laws with fitted models at delta = 0.5: the supervisor's reading (E_max = 239 GeV, D_out = D_sh, uniform gas; chi2 = 117), uniform gas with D_out,0 = 10^26.5 (chi2 = 10), thin dense layer with D_out = D_sh (chi2 = 16); 12 constraints. LHAASO-WCDA used only via its index. Lower panel: residuals.

- Script: `scripts/plot_IC443_dilution.py`; regenerate: `python -I scripts/plot_IC443_dilution.py results/IC443_dilution (naima conda env)`
- Upstream: python -I scripts/model_IC443_dilution.py fermi/gll_psc_v41.fit results/IC443_dilution/tev_inputs.csv results/IC443_dilution
- Copied from `results/IC443_dilution/fig1_sed.png`; created 2026-11-30; sha256 `fd7bf0c40f8d421a…`

![IC 443 SED with three escape/dilution pictures](fig1_sed.png)

## fig2_local_index.png
**Local photon index vs energy** (Result 3). Status: toy-model fit, not a measurement of D (decision D-016, PROPOSED).

Local photon index of the three pictures vs published indices (Fermi band pairs, MAGIC, VERITAS, WCDA). The pictures differ most at 0.1-3 TeV.

- Script: `scripts/plot_IC443_dilution.py`; regenerate: `python -I scripts/plot_IC443_dilution.py results/IC443_dilution (naima conda env)`
- Upstream: python -I scripts/model_IC443_dilution.py fermi/gll_psc_v41.fit results/IC443_dilution/tev_inputs.csv results/IC443_dilution
- Copied from `results/IC443_dilution/fig2_local_index.png`; created 2026-11-30; sha256 `2c4439c87c751a3e…`

![Local photon index vs energy](fig2_local_index.png)

## fig3_chi2_map.png
**chi2 maps in delta vs D_out,0** (Result 2). Status: toy-model fit, not a measurement of D (decision D-016, PROPOSED).

Delta-chi2 over delta and log D_out,0 (s, E_max, norm refitted) for uniform gas and a thin layer; contours 2.3 and 6.2; red diamonds = scenario A; orange band = naive delta = 2 dGamma/3.

- Script: `scripts/plot_IC443_dilution.py`; regenerate: `python -I scripts/plot_IC443_dilution.py results/IC443_dilution (naima conda env)`
- Upstream: python -I scripts/model_IC443_dilution.py fermi/gll_psc_v41.fit results/IC443_dilution/tev_inputs.csv results/IC443_dilution
- Copied from `results/IC443_dilution/fig3_chi2_map.png`; created 2026-11-30; sha256 `6f6c29a577ead7a2…`

![chi2 maps in delta vs D_out,0](fig3_chi2_map.png)
