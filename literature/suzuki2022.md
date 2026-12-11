# Suzuki, Bamba, Yamazaki & Ohira 2022 (ApJ): reading notes

*Observational constraints on the maximum energies of accelerated particles in supernova remnants: low maximum energies and a large variety.* arXiv:2110.13304, doi:10.3847/1538-4357/ac33b5. Read in full by Claude on 2026-10-16 (prompt P-0002).

## What they did

- **Sample.** 38 γ-ray SNRs, taken from the 1st Fermi-LAT SNR catalogue (30) or Zeng+2019 (35), keeping only those with individually published spectra (Table 1). SNRs outside those two lists were not considered.
- **Data.**
  - Literature spectra, including TeV.
  - Their own Fermi-LAT analysis for 15 SNRs that had no recent (post-2017) publication. This used 4FGL `gll_psc_v22`, i.e. DR1-era, a 0.1–300 GeV range and the `gll_iem_v07` diffuse model (Appendix A).
- **Model.** Phenomenological fits in **γ-ray energy**, either an exponential-cutoff power law or a broken power law, sampled with MCMC. No fit to the particle (proton) spectrum, and no naima.
- **Hadronic assumption.** They *assume* hadronic emission for all 38 objects. They acknowledge that about 9 may be inverse-Compton sources (CTB 37B, MSH 11-56, RCW 103, RCW 86, RX J1713, SN 1006, G353.6−0.7, Vela Jr, W41) and state that the trends do not change much without them (§4.7).
- **Ages.** A "best age" chosen from historical, kinematic, plasma ($n_e t$) and dynamical estimates, with a systematic factor of about 4 (Table 2). Table 2 also lists $D$, distance, $n_e$ (from X-ray), $t_{\rm dyn}$ and $t_p$ for every SNR, which is useful to us.

## Results

- $E_{\rm cut} = 1.3\,(0.67\text{–}2.4)\ {\rm TeV}\,(t/1\,{\rm kyr})^{-0.81\pm0.24}$
- $E_{\rm br} = 270\,(140\text{–}510)\ {\rm GeV}\,(t/1\,{\rm kyr})^{-0.77\pm0.23}$
- $E_{\rm br}$ is undetermined for 8 objects.
- Scatter at fixed age is 1.1–1.6 dex for $E_{\rm br}$ and 1.1–1.8 dex for $E_{\rm cut}$ (Fig. 4).
- The indices are $\Gamma_{\rm br,low} = 2.2\pm0.4$ and $\Gamma_{\rm br,high} = 2.9\pm0.7$, so $\Delta\Gamma = 0.74\pm0.51$.
- An escape-limited model with a mixture of accelerated and escaping particles (after Ohira+2010) gives **no tighter** constraints.

## Interpretation

- $E_{\rm br}$ and $E_{\rm cut}$ are read as the **maximum energy of freshly accelerated particles** (the PeVatron question), not as a transport property of the environment.
- They compare against theoretical $E_{\max}(t)$ curves: Bohm, nonlinear wave damping and ion–neutral damping, all with $B_0 = 5\,\mu$G. Only shock–ISM nonlinear damping matches the slope.
- They note a tension: hadronic SNRs sit in dense clouds, where ion–neutral damping should apply (§4.5).

## What they did *not* do, and where our project fits

1. **They never derive $D(E)$.** In the escape-limited picture $E_{\max}(t)$ is set by $D(E_{\max}) \approx \kappa u_{\rm sh} R$, so their numbers could be inverted to $D$. They do not do this; they compare to forward models with an assumed $B$.
2. **They found no correlation of $E_{\rm br}$ with $v_{\rm ave}$ or $n_e$** (Fig. 8). They blame poor parameter estimates and point to future target-proton densities (Sano et al. 2021) as the way forward (§4.1.2, §4.6). **This is our opening:** explain the 1–1.6 dex scatter through the environment, using the density of the molecular gas actually illuminated (CO/HI), not the X-ray $n_e$.
3. **No hadronic selection.** About a quarter of their sample may be leptonic.
4. **The fits are in γ-ray space**, so the proton break and the proton indices are not derived.
5. **DR1-era data** and a sample limited to SNRs already in Acero+2016 or Zeng+2019.

## Related and newer work

- Chen, Zhang, Xing, Liu & Zhou 2026, arXiv:2608.18954: time-dependent models of CRs inside the shell and escaped CRs illuminating molecular clouds, for **4 SNRs** (W51C, IC 443, W44, W28), with GeV–TeV data. They find diffusion near the SNRs suppressed below the Galactic average. This is a case study, not a population inversion. Read in full on 2026-10-16: see [chen2026.md](chen2026.md).
- Suzuki et al., ICRC 2023 (arXiv:2310.19616): a follow-up on systematic trends. Not yet read.
