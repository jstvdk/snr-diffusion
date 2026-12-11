# Rationale: CR diffusion around hadronic SNRs from γ-ray spectral breaks

*Created 2026-10-15 from prompt P-0001. This is a living document: when a decision changes it, update it here and log the change in [provenance/timeline.md](provenance/timeline.md).*

---

## 1. Origin of the idea

On 2026-10-15 the supervisor presented preliminary work: a literature compilation of the **break energy in the γ-ray SED of supernova remnants versus SNR age**. That compilation is dominated by middle-aged and old remnants (≳ 3–4 kyr), with a single young object (Cas A).

The idea is to use **hadronic** SNRs, where the γ-ray break traces a break in the parent-proton spectrum, to constrain the **cosmic-ray diffusion coefficient $D(E)$ in the SNR environment**.

The question this project asks first is a feasibility question: can we enlarge and homogenise that sample, in particular with SNRs whose γ-ray spectrum is in the Fermi-LAT catalogue but has never been modelled in a dedicated publication?

## 2. Physical basis

### 2.1 Why hadronic sources only

In a hadronic source the γ-rays come from $\pi^0$ decay after pp collisions, so the γ-ray spectrum is a smoothed image of the proton spectrum. Roughly $E_\gamma \approx 0.1\,E_p$, and the exact mapping comes out of the naima fit. A γ-ray break at $E_{\gamma,\rm br}$ therefore implies a proton break at $E_{p,\rm br} \sim 10\,E_{\gamma,\rm br}$.

In a leptonic source the break instead reflects electron cooling or injection, and it says nothing direct about proton transport. That is why the sample is restricted to hadronic sources.

### 2.2 How a break encodes transport

SNRs of middle age that interact with molecular clouds (W44, IC 443, W51C, W28) show broken-power-law spectra with $E_{\gamma,\rm br} \sim 1$–$10$ GeV. There are three families of interpretation, and each maps $E_{\rm br}$ onto transport differently.

**(a) Escape or confinement limit.** Protons above $E_{\rm br}$ are no longer confined in the emitting region. Two criteria are in common use:

- *Escape from the shock precursor:* $D(E_{\rm br})/u_{\rm sh} \simeq \kappa R_{\rm sh}$, with $\kappa \sim 0.05$–$0.1$. This gives $D(E_{\rm br}) \simeq \kappa\, u_{\rm sh} R_{\rm sh}$.
- *Diffusive leakage from a region of size $L$ over the age $t$:* $D(E_{\rm br}) \simeq L^2/(4t)$, or $L^2/(6t)$ in 3D.

In self-similar phases $u_{\rm sh} \propto R_{\rm sh}/t$, so both criteria reduce to

$$D(E_{p,\rm br}) \approx \xi\, \frac{R^2}{t},$$

where $\xi$ depends on the model. The quantity the data actually measure is $R^2/t$, so the inference is robust in its scaling. The dominant model systematic is $\xi$, that is, the geometry and which length $L$ to use. When the emission comes from a nearby cloud, $L$ may be the SNR–cloud separation rather than $R_{\rm sh}$ (Ohira, Murase & Yamazaki 2011), and particles that have escaped have a different spectrum from those still inside.

**(b) Ion–neutral damping** (Malkov, Diamond & Sagdeev 2011). In partially ionised dense gas, the Alfvén waves that resonate with particles above some momentum are damped away. Confinement then deteriorates and the spectrum steepens by **exactly one power** ($\Delta s = 1$). In this picture $E_{\rm br}$ is set by $B$, the ionisation fraction, the neutral density and the temperature. It therefore constrains the turbulence and its damping rather than giving $D$ directly. Its testable signature is $\Delta s \approx 1$.

**(c) Young SNRs** (≲ 2–3 kyr). Here the high-energy feature is usually a **cutoff** at an $E_{\max}$ that acceleration sets (limited by age or losses), at TeV energies. Cas A, for example, has a cutoff at a few TeV in γ-rays. This is a different physical quantity from (a) and (b), so putting Cas A on the same $E_{\rm br}(t)$ plot as the old SNRs needs an explicit justification.

### 2.3 Illustrative numbers (not a result)

Take $R = 10$ pc and $t = 10$ kyr. Then $R^2/(4t) \approx 7.5\times10^{26}\ \mathrm{cm^2\,s^{-1}}$ at $E_{p,\rm br} \sim 10$–$100$ GeV. Typical Galactic-average values at these energies are $\sim 10^{28}$–$10^{29}\ \mathrm{cm^2\,s^{-1}}$. Diffusion would then be suppressed by about 1–2 orders of magnitude, which matches the "suppressed diffusion near sources" picture inferred elsewhere (e.g. around W28 and in TeV halos).

### 2.4 Population view (toy scaling)

Assume $D(E) = \chi D_0 (E/E_0)^{\delta}$ and $D(E_{\rm br}) \approx \xi R^2/t$, with $R \propto t^{\eta}$. Then

$$E_{\rm br} \propto t^{(2\eta - 1)/\delta}.$$

| Phase | $\eta$ | $E_{\rm br}\propto$ | Slope for $\delta = 0.5$ |
|---|---|---|---|
| Sedov–Taylor | 2/5 | $t^{-0.2/\delta}$ | −0.4 |
| Pressure-driven snowplough | ≈ 2/7–0.3 | $t^{-(0.40\text{–}0.43)/\delta}$ | ≈ −0.8 to −0.86 |

For comparison, Suzuki et al. (2022) measured $E_{\rm br} \propto t^{-0.77\pm0.23}$. This is only a toy scaling, because real sources differ in $n$, $B$ and $R$. The robust product is **$D(E_{p,\rm br})$ computed source by source**, with the population slope used as a consistency check.

## 3. What already exists, and the gap

**Existing work:**

- **Dedicated Fermi-LAT analyses** exist for the bright SNRs that interact with molecular clouds: W44 and IC 443 (the pion-decay signature; Ackermann et al. 2013), W51C, W28, W49B and others.
- **Population studies:**
  - Zeng, Xin & Liu (2019): 35 SNRs with one-zone models; the break energy decreases with age.
  - Suzuki, Bamba, Yamazaki & Ohira (2022): $E_{\rm cut}\propto t^{-0.81\pm0.24}$ and $E_{\rm br}\propto t^{-0.77\pm0.23}$, with a large spread between objects (1.1–1.8 dex in maximum energy). **This is the closest prior work: the $E_{\rm br}$-versus-age measurement already exists.** Details:
    - 38 SNRs, with their own Fermi-LAT analysis (4FGL DR1 era) for 15 of them.
    - Phenomenological fits in γ-ray space; hadronic emission is *assumed* for all, though about 9 may be IC sources.
    - $E_{\rm br}$ is read as the *maximum energy of freshly accelerated particles*. They never invert it to $D(E)$.
    - They found **no correlation** of $E_{\rm br}$ with shock speed or X-ray $n_e$, and point to better target-gas densities as the next step.

    Full notes: [literature/suzuki2022.md](literature/suzuki2022.md).
  - First Fermi-LAT SNR Catalog (Acero et al. 2016): 279 SNRs analysed above 1 GeV, so it is blind to breaks below about 1 GeV.
- **Case studies inferring locally suppressed $D$:**
  - W28;
  - G213.0−0.6, where $D$ is about 10× below the Galactic value;
  - Chen et al. 2026 (arXiv:2608.18954): time-dependent models with escaped CRs for W51C, IC 443, W44 and W28, fitting $\chi = D/D_{\rm Gal} \approx 0.04$–$0.29$ at 10 GeV. These are model-dependent, with age and geometry held fixed; see [literature/chen2026.md](literature/chen2026.md).
- **Added 2026-10-26 (P-0017; abstracts only, see [literature/environment_prior_work.md](literature/environment_prior_work.md)):**
  - **Li & Chen 2012** (MNRAS, arXiv:1108.4541) already model the GeV breaks of 9 interacting SNRs (8 of them in the supervisor's table) with escaping CRs, and find $D\sim10^{-2}D_{\rm Gal}$ and $\delta\approx0.5$–0.7. "Breaks imply suppressed $D$" is therefore not new in itself.
  - The **Sano/Fukui group** derives CO+HI target-proton densities and $W_p$ for 16 γ-ray SNRs (an age–$W_p$ relation), but does not relate them to $E_{\rm br}$ or $D$.
- Searches on 2026-10-15 found **no second Fermi-LAT SNR catalogue** and **no 4FGL-DR4-based population study of SNR spectral breaks**. This is not proof that none exists; a proper literature review must confirm it.

**Where this project can add something** (re-ranked on 2026-10-16 after reading Suzuki+2022 in full; see D-008):

0. **Explaining the scatter, not re-measuring the trend.** At fixed age, $E_{\rm br}$ scatters by 1–1.6 dex, and Suzuki+2022 could not explain it with X-ray $n_e$ or shock speed. If the break is a transport feature, the scatter should follow the *environment*: the density of the molecular gas actually illuminated (from CO/HI), the ionisation, and the SNR–cloud geometry. This is the strongest hook, and it decides which quantities the census must collect.
1. **Homogeneity.** Literature values of $E_{\rm br}$ come from different data spans (3–12 yr), diffuse models and spectral models. Some quote the γ-ray break and others the proton break; some fit hadronic models and others phenomenological ones. Re-deriving them uniformly is valuable in itself.
2. **The young end** (≲ 3 kyr) is sparsely populated.
3. **The physics step.** Converting $E_{\rm br}$ into $D(E)$ for the whole hadronic sample, with per-source $R$, $t$, $n$ and $u_{\rm sh}$ and with the age and distance uncertainties propagated, does not seem to have been done. This needs verifying.
4. **Unpublished sources:** SNRs with 4FGL counterparts but no dedicated spectral study.

## 4. Strategy (staged)

| Stage | Goal | Main inputs | Output |
|---|---|---|---|
| **1. Census** | Find which Galactic SNRs have a GeV counterpart, what the catalogue says about their spectra, and which are already published | Green (2024) SNR catalogue, 4FGL-DR4 | Census table and a selection funnel |
| **2. Hadronic shortlist** | Select sources where a break traces proton transport | Molecular-cloud interaction evidence (OH 1720 MHz masers, broadened CO lines, Zhou et al. 2023), 4FGL curvature, pulsar/PWN confusion | Shortlist with explicit criteria |
| **3. SED modelling** | Measure $E_{p,\rm br}$ with posteriors | Catalogue band fluxes, naima `PionDecay` (Kafexhiu et al. 2014) with BPL/ECPL/ECBPL proton spectra, MCMC; a leptonic model for comparison | $E_{p,\rm br}$, $\Delta s$, $W_p$ per source |
| **4. Dedicated LAT analysis** | Cover sources where the catalogue SED is not enough | Fermi-LAT photon data (~17 yr), fermipy | Refined SEDs |
| **5. Physics** | Turn breaks into transport | $E_{p,\rm br}$, $R$, $t$, $n$, $u_{\rm sh}$ | $D(E_{p,\rm br})$ per source and population trends, tested against mechanisms (a)–(c) |

## 5. Feasibility assessment (2026-10-15, to be revised after Stage 1)

**The catalogue-only route (Stages 1–3 on 4FGL values).**

Advantages:
- It is fast: the census takes days.
- Every source has band fluxes from 50 MeV to 1 TeV.
- The catalogue already gives log-parabola and cutoff fits, a curvature significance and the peak energy, so curvature can be screened before any fitting.

Limitations:
- **Coarse energy resolution.** The bands are about half a decade wide, so a 1–10 GeV break falls in one or two bands. $E_{\rm br}$ is then uncertain by a factor of about 2–3 unless the source is bright.
- **The low-energy bands (≲ 300 MeV) in the Galactic plane are dominated by systematics** from the diffuse model and the broad PSF. The pion bump itself is therefore not reliably constrained by catalogue values, although the GeV break is better placed.
- **Source modelling.** SNR emission is often split into several point sources or described by a spatial template. Analysis flags and "c" sources need handling.
- **Selection effect.** The bright, well-measured hadronic SNRs are already published, and the unpublished ones are mostly fainter. Those will probably need a dedicated analysis (Stage 4) anyway.

**Expectation.** This is an order-of-magnitude guess, to be replaced by the census numbers:
- several tens of Green SNRs with a 4FGL counterpart;
- of these, a few tens with evidence of molecular-cloud interaction;
- of those, only a handful to about 10 where a catalogue SED alone constrains a break *and* no dedicated study exists.

The main scientific value is therefore probably **(i) a homogeneous hadronic sample and (ii) the conversion to $D$**, with new sources as a bonus. The catalogue route is still the right first step: it is cheap, and it shows exactly where dedicated analysis is needed.

**The dominant systematic on $D$ is not the statistical error on $E_{\rm br}$.** It is the distance ($D \propto R^2 \propto d^2$), the age (often uncertain by a factor of about 2) and the model factor $\xi$. All three must be carried through to the final values.

## 6. Risks and mitigations

| Risk | Mitigation |
|---|---|
| A leptonic source is classified as hadronic (bremsstrahlung can mimic a low-energy turnover) | Require evidence from the environment; where possible, use the radio synchrotron spectrum to constrain the electrons; compare against a leptonic model |
| Ambiguous association (a pulsar or PWN in the field) | Flag and exclude in the main sample, and keep a separate list |
| Heterogeneous ages and distances | Keep a per-source table of the adopted $t$ and $d$, with references and uncertainties |
| Mechanisms (a) and (b) are degenerate | Fit with $\Delta s$ free and with $\Delta s = 1$; report $D$ under each assumption |
| Overlap with Suzuki et al. (2022) and Zeng et al. (2019) | Agree on the novelty with the supervisor early (see decision D-008) |

## 7. Tools

- Python: `astropy`, `numpy`, `scipy`, `matplotlib`, `astroquery`
- `naima` (with `emcee`) for the SED modelling
- `fermitools` and `fermipy` for Stage 4

## 8. Key references

✓ = located online on 2026-10-15. Unmarked entries are from memory; **verify the bibliographic details before citing**.

- ✓ Ballet et al. 2023, *4FGL-DR4*, arXiv:2307.12546 (DR3 paper: Abdollahi et al. 2022, ApJS 260, 53, which the FSSC says to cite as well)
- ✓ Green 2024, *An updated catalogue of 310 Galactic SNRs*, J. Astrophys. Astron. 45; arXiv:2411.03367
- ✓ Suzuki, Bamba, Yamazaki & Ohira 2022, ApJ, doi:10.3847/1538-4357/ac33b5; arXiv:2110.13304
- ✓ Zeng, Xin & Liu 2019, *Evolution of high-energy particle distribution in SNRs*, arXiv:1811.12644
- ✓ Zhou, Su et al. 2023, *A systematic study of associations between SNRs and molecular clouds*, ApJS; arXiv:2308.03484
- ✓ Ferrand & Safi-Harb 2012, *SNRcat*; arXiv:1202.0245
- ✓ Malkov, Diamond & Sagdeev 2011, Nature Commun. 2, 194; arXiv:1004.4714
- ✓ Ohira, Murase & Yamazaki 2011, MNRAS 410, 1577; arXiv:1007.4869
- Acero et al. 2016, *First Fermi-LAT SNR Catalog*, ApJS 224, 8
- Ackermann et al. 2013, Science 339, 807 (pion-decay signature in IC 443 and W44)
- Gabici, Aharonian & Casanova 2009, MNRAS 396, 1629
- Celli, Morlino, Gabici & Aharonian 2019, MNRAS (CR escape and suppressed diffusion around SNRs)
- Jiang et al. 2010, ApJ 712, 1147 (SNR–molecular-cloud interaction list)
- MAGIC Collaboration (Ahnen et al.) 2017, MNRAS 472, 2956 (Cas A cutoff)
- Kafexhiu et al. 2014, PRD 90, 123014 (pp → γ parametrisation used by naima)
- Zabalza 2015, *naima*, ICRC; arXiv:1509.03319
- Wood et al. 2017, *fermipy*, ICRC; arXiv:1707.09551
