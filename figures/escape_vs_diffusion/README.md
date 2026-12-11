# Escape-history vs diffusion terms in the slope above the break

## escape_vs_diffusion_terms_CM2026_IC443.png
How much the proton spectrum steepens above the break (Δq) for IC 443, using the Celli & Morlino 2026 (arXiv:2609.35093, Table 1) parameters:
- t = 8 kyr, t_Sed = 551 yr, p_M = 100 TeV;
- p_max ∝ t^-3 (their "δ" = our β = 3);
- D_out = 0.3 × 10^28 (E/10 GeV)^(1/3);
- R = 7.7 pc, uniform gas in R.

The blue band is the diffusion term 3δ_D/2, the orange band the escape-history term, and the black line the exact shell-source result.

Main point: within about one decade above E_max, escape history dominates the steepening. The asymptotic 3δ_D/2 is approached only ~2–3 decades above the break.

This is our toy reconstruction, not their calculation. Their Sedov interior gas profile is not included; it probably makes the drop near the break steeper.

- Script: `scripts/plot_escape_vs_diffusion_terms.py`; regenerate: `python -I scripts/plot_escape_vs_diffusion_terms.py figures/escape_vs_diffusion/escape_vs_diffusion_terms_CM2026_IC443.png` (naima env).
- Created 2026-12-01; sha256 46913ff73baf54381c41d85c79acc05ea38488f3609f8af5741ac52025ceb057
